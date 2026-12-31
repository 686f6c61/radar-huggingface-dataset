# ProprietaryLegal/dsv41-sampled-drafting

## Resumen

DSV41 sampled drafting (PP4) es un componente de decodificacion especulativa desarrollado por PLI Labs, el brazo de investigacion abierta de Proprietary Legal Intelligence, para acelerar la inferencia de DeepSeek-V4.1-Flash. Concretamente, implementa un borrador (drafter) que muestrea tokens en dos RTX 3090 conectadas por NVLink y envia las probabilidades de cada token al modelo objetivo, de modo que el verificador emplee ambas distribuciones y preserve la ley de muestreo del modelo objetivo. La probabilidad de aceptacion esperada es la suma del minimo de las dos probabilidades para cada token.

El repositorio no contiene pesos de un modelo generativo independiente, sino codigo y utilidades de despliegue para el pipeline de speculative decoding con DeepSeek-V4.1-Flash en configuraciones de 2x DGX Spark mas 2x RTX 3090 con offload x86. La model card indica explicitamente que esta instantanea del 27 de octubre de 2026 esta retirada: PLI Labs retiro DGX sPLIce para DeepSeek-V4.1-Flash-1017 el 5 de noviembre de 2026 y redirige a una configuracion posterior con DeepSeek-V4.1-Flash-1214 sobre dos DGX Spark.

Su relevancia es acotada y experimental: el muestreo con preservacion exacta de la distribucion del objetivo es un problema conocido en decodificacion especulativa (sin el, el sesgo de aceptacion altera la salida), y la model card aporta mediciones concretas de aceptacion, coste del selector y una advertencia honesta de que la prueba en hardware del 28 de octubre no establecio una ganancia de velocidad frente al esquema adaptativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificacion especulativa (drafter muestreado con verificacion exacta del modelo objetivo DeepSeek-V4.1-Flash); no disponible la arquitectura interna del borrador |
| Parametros totales | No disponible (el repositorio contiene codigo de servicio, no pesos publicados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 (mencionado en las etiquetas y en el proyecto asociado) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (se distribuye codigo Python y scripts de despliegue; el modelo objetivo se sirve con vLLM) |

## Arquitectura y entrenamiento

El componente implementa un esquema de decodificacion especulativa de tipo borrador muestreado: el borrador (PP4) genera borradores en dos RTX 3090 unidas por NVLink y transmite al verificador las probabilidades asociadas a cada token propuesto, no solo los tokens. El verificador combina la distribucion del borrador y la del modelo objetivo para aceptar o rechazar, de forma que la distribucion final de salida coincide con la del modelo objetivo. La aceptacion esperada por ronda es la suma, token a token, del minimo de ambas probabilidades.

El codigo se organiza en rutas de offload (`code/offload/dspark/probabilistic/`), muestreo en el worker (`offload/dspark/worker/sampled*.py`, `sample_policy.py`), transporte de probabilidades en el lado Spark (`remote_dspark/sampled_wire.py`) y un conjunto de auditoria para los sorteos aleatorios del verificador (`offload/audit/verifier_rng/`), orientado a evitar una clase de bug de vLLM. Los controles de admision incluyen calificacion del par fisico, una compuerta de empates cercanos en modo greedy con techo registrado de 1,1 nats y sondas KL. No se proporcionan datos de entrenamiento, numero de tokens ni proceso de RLHF/DPO, porque no se trata de un modelo entrenado sino de infraestructura de inferencia.

## Capacidades

- Decodificacion especulativa con muestreo en el borrador y verificacion exacta en el modelo objetivo (DeepSeek-V4.1-Flash).
- Preservacion de la ley de muestreo del objetivo mediante combinacion de distribuciones en el verificador.
- Transporte de probabilidades del borrador entre el lado Spark y el worker remoto.
- Auditoria de los sorteos aleatorios del verificador para evitar sesgos introducidos por el generador de numeros aleatorios.
- Compuertas de admision: calificacion del par fisico, empate cercano en greedy con techo de 1,1 nats y sondas KL.
- Modo de politica de produccion que compara el esquema PP4 frente al calendario adaptativo de profundidad de produccion.
- Metricas de evaluacion: borradores aceptados por ronda, tokens confirmados por ronda y tokens por segundo de decodificacion del servidor.
- Soporte de configuracion con profundidad fija (instalacion de top-32 con profundidad 5 y profundidad adaptativa desactivada).
- No se documentan capacidades de generacion autonoma de texto, codigo, matematicas, vision, tool calling ni agentes, ya que el artefacto es un componente de inferencia y no un modelo de proposito general.

## Casos de uso

- Aceleracion de la inferencia de DeepSeek-V4.1-Flash en equipos pequeños: el componente permite desplegar el modelo objetivo en 2x DGX Spark y delegar la generacion de borradores en 2x RTX 3090, con lo que se evita servir el modelo completo en hardware de gran formato.
- Investigacion en decodificacion especulativa exacta: sirve como implementacion de referencia para estudiar como preservar la distribucion de muestreo del objetivo cuando el borrador tambien muestrea, un caso habitualmente ignorado en implementaciones que solo usan borradores greedy.
- Auditoria de sesgo en verificadores: el directorio `offload/audit/verifier_rng/` permite comprobar que los sorteos del verificador no introducen sesgo, util para equipos que validan pipelines de serving propietarios.
- Evaluacion comparativa de politicas de profundidad: el modo de politica de produccion compara PP4 con el calendario adaptativo, lo que permite medir si el coste extra por ronda se compensa con una mayor aceptacion.
- Reproduccion de mediciones en laboratorio: los scripts de ventana (`offload/launch/windows/pp4_*.py`) y el replay offline permiten reproducir las cifras de aceptacion (2,092 a 2,306 borradores aceptados por ronda) en un entorno controlado.
- Integracion en despliegues legales con vLLM: al estar empaquetado con `library_name: vllm` y licencia Apache-2.0, puede incorporarse en infraestructura de retrieval y flujos por etapas de una organizacion juridica que ya use vLLM, siempre que se acepte el estado experimental del componente.
- Referencia de ingenieria para offload x86: los scripts y la guia de instalacion documentan un patron de offload a un host x86 junto con el borrador en GPU, reutilizable en otros despliegues con memoria limitada.

## Benchmarks y rendimiento

| Metrica | Valor | Etiqueta |
|---|---|---|
| Borradores aceptados por ronda a profundidad fija 5, greedy a muestreado (replay offline) | 2,092 a 2,306 (+10,2 %) | Medido (offline) |
| Tokens confirmados por ronda (1 + aceptados) | 3,092 a 3,306 (+6,9 %; intervalo del 95 % de la diferencia: +5,7 a +8,2 %) | Medido (offline) |
| Coste del selector de muestreo | +0,31 ms por ronda con 1 usuario; +0,79 ms con 4 usuarios | Medido |
| Ganancia neta de decodificacion por usuario tras el coste del selector | +3 a +6 % | Estimado |
| Decodificacion extremo a extremo en hardware | La prueba del 28 de octubre no establecio ganancia de velocidad frente al calendario adaptativo | Prueba en hardware |

La model card corrige una version anterior del 27 de octubre de 2026 que publicaba +10,5 % de aceptacion y +7,1 % de entrega, por redondeo previo a la division; las cifras exactas son las de la tabla. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Entorno de referencia: 2x DGX Spark (GB10) para el modelo objetivo DeepSeek-V4.1-Flash, 2x NVIDIA RTX 3090 unidas por NVLink para el borrador y un host x86 para offload.
- GPU del borrador: dos RTX 3090, con el worker de dos tarjetas (`dsv41-dspark-drafter-tp2-nvlink`) y el overlay correspondiente de Spark.
- Alternativa posterior: DeepSeek-V4.1-Flash-1214 con cuantizacion EXL3 sobre 2x DGX Spark en TP2 (proyecto DGX Megaspeed Honeypot).
- VRAM estimada: no disponible en la informacion proporcionada.
- Despliegue: vLLM como libreria declarada; scripts de lanzamiento para ventanas PP4, worker remoto de borrador y overlay de Spark.
- Comunicacion entre nodos: NVLink entre las 3090 y transporte RDMA entre Spark y el worker (etiqueta `rdma`).
- Latencia: el selector de muestreo anade 0,31 ms por ronda con un usuario y 0,79 ms con cuatro usuarios.
- Throughput: metrica primaria en tokens por segundo de decodificacion del servidor; la ganancia neta estimada por usuario es de +3 a +6 % tras el coste del selector, sin ganancia demostrada de extremo a extremo en la prueba de hardware del 28 de octubre.
- Estado de pruebas: 529 superadas, 146 fallidas o con error (tests distintos) y 28 omitidas en entorno solo CPU sin red; de las fallidas, 84 fallan tambien en el commit privado de origen, 54 requieren datos alojados en los servidores del autor y 8 requieren archivos del arbol completo.

## Comparativa con modelos similares

| Aspecto | DSV41 sampled drafting (PP4) | Borradores greedy en vLLM | Esquema adaptativo de produccion (DGX sPLIce) |
|---|---|---|---|
| Tipo | Borrador muestreado con verificacion exacta de distribuciones | Borrador greedy sin muestreo en el borrador | Calendario adaptativo de profundidad |
| Parametros | No disponible | No disponible | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Aceptacion medida | 2,092 a 2,306 borradores por ronda a profundidad 5 | No disponible | No establecida frente a PP4 en la prueba del 28 de octubre |
| Licencia | Apache-2.0 | Apache-2.0 (vLLM) | No disponible |
| Estado | Retirado el 5 de noviembre de 2026 | Activo en vLLM | Retirado para DeepSeek-V4.1-Flash-1017 |
| Disponibilidad | Codigo y guias en GitHub; pesos no publicados en el repositorio | Disponible en vLLM | Redirigido a configuracion 1214 sobre 2x DGX Spark |

No se dispone de datos de modelos comparables en la informacion proporcionada para otras metricas.

## Limitaciones y advertencias

- El proyecto esta marcado como retirado (Retired) para DeepSeek-V4.1-Flash-1017 desde el 5 de noviembre de 2026; la propia model card redirige a una instalacion posterior con DeepSeek-V4.1-Flash-1214.
- No se distribuyen pesos de modelo en este repositorio: contiene codigo de servicio, scripts de admision y pruebas. No puede usarse como modelo autonomo.
- La prueba en hardware del 28 de octubre de 2026 no establecio ganancia de velocidad frente al calendario adaptativo; la configuracion instalada no tiene prueba de velocidad separada frente a su configuracion de rollback.
- La ganancia neta por usuario (+3 a +6 %) es una estimacion, no una medicion de extremo a extremo.
- La correccion de cifras publicada indica que la version inicial de la model card contenia porcentajes redondeados de forma incorrecta; conviene usar los valores exactos.
- La bateria de pruebas presenta 146 fallos o errores en el entorno CPU sin red, con dependencias de GPU, hosts de servicio, estado de despliegue y datos no incluidos.
- Los scripts de staging requieren variables de entorno y placeholders de IDs de GPU que deben sustituirse manualmente; no es un despliegue listo para produccion.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni evaluaciones de calidad del modelo subyacente.
- La licencia Apache-2.0 permite uso comercial del codigo, pero los derechos de los modelos subyacentes (DeepSeek-V4.1-Flash) y de las dependencias de terceros deben verificarse en `NOTICE` y `LICENSES/`.
- Los nombres de host y rutas son roles y rutas neutras (`/opt/dsv41`); el propietario debe adaptarlos a su infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/dsv41-sampled-drafting
- Repositorio principal: https://github.com/ProprietaryLegal/dsv41-sampled-drafting
- Codigo fuente completo (dsv41-offload): https://github.com/ProprietaryLegal/dsv41-offload
- Worker remoto del borrador: https://github.com/ProprietaryLegal/dsv41-remote-dspark-drafter-3090
- Hub de PLI Labs: https://github.com/ProprietaryLegal/pli-labs
- DGX sPLIce: https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload
- DeepSeek-V4.1-Flash-1214 EXL3 2x DGX Spark TP2: https://huggingface.co/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Repositorio Megaspeed Honeypot: https://github.com/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Informe de pruebas: https://github.com/ProprietaryLegal/dsv41-offload/blob/main/reports/tests/TESTS.md
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
- Nota: la model card referencia el directorio `code/offload/dspark/probabilistic/pp4/RUNTIME.md` y los arboles `lane/pp4-win2` y `lane/pp4-promote` dentro de `dsv41-offload`, sin URL directa proporcionada.
