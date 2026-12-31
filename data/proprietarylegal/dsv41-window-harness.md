# ProprietaryLegal/dsv41-window-harness

## Resumen

`dsv41-window-harness` es un paquete de codigo de evaluacion (harness) publicado por PLI Labs, el brazo de investigacion abierta de Proprietary Legal Intelligence, para medir de forma rigurosa y reproducible cambios de configuracion en un servidor de inferencia LLM en produccion basado en DeepSeek-V4.1-Flash. No es un modelo de pesos: el repositorio contiene las reglas de decision, las puertas de correccion, el encadenado de ventanas de medida y las herramientas de coordinacion necesarias para comparar brazos de control y candidatos sobre el mismo hardware que atiende peticiones reales.

El diseno es inusual: las ventanas de medida son "fenced" (cercadas), es decir, se pausa el servicio, se alternan arranques de control y candidato, se aplica una regla fijada de antemano, se restaura el servicio y se verifican seis referencias greedy. El paquete incluye la regla de decision v2 (intervalos pareados o de Welch, cuantiles t, manejo de direccion para metricas donde menor es mejor), un archivo de control append-only encadenado por hash y filtros de resolucion estadistica que rechazan mediciones cuya ganancia esperada sea inferior a dos veces la semianchura del 95 % que su diseno puede resolver.

Su relevancia ahora es metodologica mas que de modelo: la propia documentacion reconoce que este snapshot del 27 de octubre de 2026 corresponde a la revision 3 del harness compartido y que DGX sPLIce fue retirado el 5 de noviembre de 2026 en favor de DeepSeek-V4.1-Flash-1214 sobre dos DGX Spark. El paquete sirve como referencia citable para disenar A/B tests estadisticamente sanos en servidores LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: paquete de codigo Python de evaluacion y orquestacion para servidores vLLM (harness) |
| Parametros totales | no disponible (no aplica; el modelo servido es DeepSeek-V4.1-Flash-1017, del que este repositorio no publica conteo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las celdas de medida incluyen prompts de 32K y 150K) |
| Tipos de cuantizacion | no disponible en la ficha; las etiquetas mencionan EXL3 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica (repositorio de codigo; dependencia de inferencia sobre vLLM) |

## Arquitectura y entrenamiento

No hay arquitectura de red ni entrenamiento que describir: se trata de un conjunto de modulos Python que envuelven el ciclo de vida de un despliegue vLLM y exigirian una infraestructura concreta para funcionar en vivo (dos DGX Spark sirviendo peticiones, un coordinador y seis prompts de referencia aportados por el operador). La logica principal son: `decision_v2.py` (emite WIN, LOSS o INCONCLUSIVE por celda a partir de arranques repetidos de control y candidato, con intervalos pareados o de Welch y cuantiles t), `chain.py` y sus scripts asociados (modo cadena con produccion deliberadamente caida entre ventanas, marcador fail-closed, puerta que rechaza arrancar contra produccion activa y ruta de aborto con restauracion estricta), `hold_admission.py` y `scoped_remote.py` (admission de HOLD y comandos remotos cercados bajo scopes systemd propios), `post_close_watch.py` y `production_health.py` (vigilancia posterior al cierre), y `greedy_kl.py`, `up2_checks.py` y `checks.py` (puertas de correccion con referencias greedy y cotas de KL).

Los aprendizajes tecnicos que el propio harness documenta son la parte mas sustantiva: medir solo donde los brazos difieren (un schedule de profundidad K5 fue rechazado en celdas de un solo usuario donde era identico al control, un A/A que bajo la regla WIN2 es INCONCLUSIVE); evitar que las metricas guardia hagan facil perder (contar metricas secundarias como perdida ante una repeticion hacia rechazar un candidato sin efecto real entre el 16 % y el 33 % de las veces y aceptarlo entre el 1,4 % y el 1,8 % en simulacion, por lo que ahora una guardia solo causa LOSS si todo su intervalo del 95 % cae por debajo de cero); usar un multiplo fijo de la desviacion tipica del control en lugar de un rango que se ensancha con las repeticiones; y la capa R3, con limite de dos ventanas contadas por carril, filtro de resolucion, puerta distribucional (top-20 log-probabilidades del siguiente token en 64 prompts de corpus publico, sin texto generado), piloto A/A sembrado y celdas pareadas con semillas y contadores por peticion.

## Capacidades

- Regla de decision estadistica por celda con tres resultados (WIN, LOSS, INCONCLUSIVE) y manejo de direccion para metricas donde menor es mejor.
- Encadenado de ventanas de medida con produccion caida entre ellas y restauracion estricta mediante ruta de aborto.
- Verificacion previa de arranque (smoke start): salud, un prompt greedy y una peticion sembrada cuyas metricas de speculative decoding deben moverse antes de consumir una ventana.
- Puertas de correccion de salida: referencias greedy frente a un registro de tolerancia para casos casi empatados y cotas de probabilidad KL.
- Archivo de control append-only encadenado por hash con recalculado de historico.
- Limite de dos ventanas contadas por carril; una tercera exige una hipotesis nueva fechada.
- Filtro de resolucion que rechaza mediciones cuya ganancia esperada no alcance el doble de la semianchura del 95 % que el diseno puede resolver.
- Puerta distribucional sobre log-probabilidades de tokens, sin generar texto.
- Vigilancia de salud tras el cierre de ventana y prueba de que ambos nodos estan en silencio.
- No ofrece generacion de texto propia, tool calling, agentes ni capacidades multilingues: esas dependen del modelo servido por vLLM.

## Casos de uso

- Diseno de evaluaciones A/B en servidores LLM de produccion: el harino implementa el protocolo completo para comparar dos configuraciones (cuantizacion, esquema de speculative decoding, offload) sobre el mismo hardware que sirve trafico, pausando servicio y cotejando contra seis referencias greedy; es adecuado porque fija la regla de decision antes de observar los datos.
- Auditoria forense de perdidas de rendimiento: el archivo de control append-only encadenado por hash y el recalculado de historico permiten reconstruir por que una celda se etiqueto como LOSS o INCONCLUSIVE en una fecha concreta.
- Integracion en CI/CD de un despliegue vLLM: la puerta de admision y el smoke start actuan como precondiciones automatizadas que impiden arrancar una ventana contra produccion activa o un HOLD ajeno, y validan que el candidato funciona antes de gastar una ventana contada.
- Analisis estadistico reproducible de mediciones de inferencia: `decision_v2.py` puede estudiarse de forma aislada, junto con la documentacion `WIN2.md` que incluye tasas medidas de rechazo y aceptacion sin efecto, como referencia docente o para copiar la metodologia a otros servidores.
- Control de calidad de la salida del modelo en cambios de configuracion: las puertas de KL y las referencias greedy con tolerancia registrada detectan deriva numerica o de calidad al activar cuantizacion EXL3 o speculative decoding.
- Proteccion contra resultados inflados por efecto de arranque en frio: las celdas pareadas con semilla, contadores por peticion y prueba de prefijo caliente o frio impiden atribuir al cambio un efecto que es solo de cache o de calentamiento.
- Planificacion de presupuesto de experimentacion: el limite de dos ventanas por carril y el filtro de resolucion evitan gastar tiempo de produccion en pruebas cuya ganancia esperada esta por debajo de lo detectable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentacion cita tasas de simulacion de la regla de decision (rechazo del 16 % al 33 % y aceptacion del 1,4 % al 1,8 % de candidatos sin efecto real bajo el criterio anterior, y tasas de rechazo y aceptacion sin efecto bajo la regla WIN2), pero son propiedades del test estadistico, no del modelo.

## Requisitos de hardware

- No aplica para inferencia: el paquete no incluye pesos. Se instala sobre un despliegue existente con vLLM y una libreria `vllm` en la ficha.
- Un despliegue en vivo exige el entorno completo de DGX sPLIce: 2x DGX Spark mas 2x RTX 3090 como drafter con offload en x86, segun la documentacion del proyecto padre (ya retirado el 5 de noviembre de 2026).
- Se requiere acceso a systemd con scopes propios para ejecutar comandos remotos cercados y capacidad de detener y restaurar el servicio que atiende trafico.
- GPU recomendadas: no disponible. Las etiquetas apuntan a DGX Spark y GB10, pero el repositorio no publica requisitos de VRAM.
- Opciones de despliegue: vLLM (unica libreria declarada); llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No hay modelos comparables en la informacion disponible: se trata de un arnes de evaluacion, no de un modelo, y no se han facilitado proyectos de evaluacion alternativos con los que contrastar parametros, contexto o rendimiento.

| Aspecto | dsv41-window-harness | Modelos de pesos comparable | Arneses de evaluacion alternativos |
|---|---|---|---|
| Tipo | Paquete de codigo de evaluacion | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Hardware | Requiere despliegue vLLM en vivo | no disponible | no disponible |
| Disponibilidad | GitHub y Hugging Face de PLI Labs | no disponible | no disponible |

## Limitaciones y advertencias

- El proyecto esta retirado: DGX sPLIce para DeepSeek-V4.1-Flash-1017 se desactivo el 5 de noviembre de 2026 y el autor remite a DeepSeek-V4.1-Flash-1214 en dos DGX Spark.
- El paquete enfocado omite los runners de experimentos individuales; para el checkout completo hay que acudir al archivo `dsv41-offload`, rama `lane/win2`.
- Una ventana en vivo exige el despliegue completo, un coordinador y seis prompts de referencia aportados por el operador: no es ejecutable sin esa infraestructura.
- El diseno pausa el servicio de produccion durante la medida, por lo que su uso tiene un coste directo de disponibilidad.
- La ficha del repositorio no publica idiomas, contexto, cuantizaciones ni requisitos de VRAM; cualquier estimacion al respecto seria especulativa.
- No hay informacion sobre sesgos, riesgo de alucinacion del modelo subyacente ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0 del propio paquete.
- Las reglas estadisticas estan calibradas para celdas concretas (tamanos de prompt, formas de batch y presupuestos del modulo `gb10_budget`); aplicar las conclusiones a otras cargas no esta respaldado por la documentacion.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/dsv41-window-harness
- Codigo y documentacion: https://github.com/ProprietaryLegal/dsv41-window-harness
- Fuente completa: https://github.com/ProprietaryLegal/dsv41-offload
- Rama con la revision 3 del harness: https://github.com/ProprietaryLegal/dsv41-offload/tree/lane/win2
- Instrucciones del runner: `code/offload/launch/windows/README.md` (dentro del repositorio)
- DGX sPLIce (proyecto padre, retirado): https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload
- DGX Megaspeed Honeypot (DeepSeek-V4.1-Flash-1214 en 2x DGX Spark): https://github.com/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Pesos de DGX Megaspeed Honeypot: https://huggingface.co/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Hub de PLI Labs: https://github.com/ProprietaryLegal/pli-labs
- Publicador: https://proprietarylegal.ai/labs.html
- Web de Proprietary Legal Intelligence: https://proprietarylegal.ai
