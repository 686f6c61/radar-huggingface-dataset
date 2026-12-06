# voodooquant/Hy4-flash-DFly2-PTQR-INT8-W8A8-GS128

## Resumen

Hy4-flash-DFly2-PTQR-INT8-W8A8-GS128 es un modelo borrador (draft model) de decodificacion especulativa, no un modelo generativo autonomo. Lo publica el usuario voodooquant como cuantizacion INT8 del drafter DFly2 que acompana al modelo objetivo tencent/Hy4-flash. Su funcion es proponer tokens candidatos que el modelo objetivo verifica en paralelo, acelerando la decodificacion sin alterar la distribucion de salida del modelo grande.

El checkpoint contiene cinco capas transformer mas una red de correccion de estado oculto, con 845.686.433 parametros en formato safetensors (0,9 GB). Las proyecciones se almacenan en INT8 simetrico con una escala FP16 separada por cada 128 canales de entrada, y las entradas desplegadas usan INT8 con escalas dinamicas por token y por grupo. La atencion emplea MLA agrupada en INT8 para query y KV, con productos probabilidad/valor en FP16.

Su relevancia es de nicho pero concreta: permite ejecutar el pipeline especulativo de Hy4-flash en hardware AMD (MI100, ROCm) con un drafter de menos de 1 GB, compartiendo las cache KV del objetivo en las capas 25, 29, 33, 37 y 41. No es utilizable de forma independiente: requiere el embedding de tokens, la cabeza de vocabulario, el estado oculto, los indices dispersos y las cinco cache MLA del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas con red de correccion de estado oculto (drafter de decodificacion especulativa DFly2) |
| Parametros totales | 845.686.433 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como valor propio; hereda la cache KV del objetivo (capas 25, 29, 33, 37 y 41) |
| Tipos de cuantizacion | INT8 W8A8, simetrico, grupos de 128 canales (GS128), PTQR |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 (license: other) |
| Formato de pesos | safetensors (libreria vllm) |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo de cinco capas que reutiliza la atencion MLA del objetivo mediante cache KV compartida de las capas 25, 29, 33, 37 y 41 (numeradas desde cero). Incorpora una red de correccion de estado oculto que ajusta la prediccion a partir del historial de tokens borrador ya emitidos, de modo que ve en entrenamiento la misma historia que encontrara en inferencia. La cuantizacion PTQR optimiza pesos y escalas de proyeccion a traves de la propia operacion de redondeo del formato desplegado, en lugar de cuantizar a posteriori.

El entrenamiento es por destilacion desde las distribuciones corregidas de siguiente token del drafter original, sobre estados reales del objetivo. Se ejecuto una tanda PTQR de 60 pasos sobre 52 secuencias de entrenamiento y 12 de validacion, con el profesor congelado. El decodificador de ancho fijo upstream omite la cabeza de confianza adaptativa, pero el checkpoint conserva sus dos tensores originales.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa: emite borradores que el modelo objetivo Hy4-flash verifica.
- Decodificacion con multiples propuestas por ronda: la receta de referencia usa 7 propuestas, grupo de escala latente 128 y grupo rotatorio 64.
- Aprovechamiento de contexto largo del objetivo: validado con prefijos calientes de 16k tokens en cargas de herramientas.
- Servicio multi-stream: medido con ocho flujos concurrentes sobre cuatro GPU MI100.
- No soporta tool calling, agentes, vision ni audio por si mismo; esas capacidades pertenecen al modelo objetivo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia de Hy4-flash en produccion: el drafter propone tokens que el objetivo valida en paralelo, reduciendo el coste por token generado en despliegues con vLLM y el metodo de especulacion dfly.
- Despliegue en clústeres AMD MI100: la receta validada usa cuatro MI100 limitadas a 105 W, con 109,1 tok/s agregados en ocho flujos y 2,57 tokens emitidos por ronda, lo que encaja en infraestructura ROCm existente.
- Servicio de revision de codigo a gran escala: las pruebas de referencia usaron ocho prompts de revision de codigo de aproximadamente 2k tokens generando 256 tokens cada uno a temperatura 1,0, top-p 0,95 y top-k 20.
- Cargas de agentes con herramientas y contexto largo: el prefijo caliente de 16k tokens y los ocho flujos concurrentes son representativos de pipelines de function calling multi-turno.
- Reduccion de VRAM en nodos con GPU limitadas: al ocupar menos de 1 GB en INT8, el drafter apenas resta memoria al objetivo, a diferencia de un drafter en FP16.
- Investigacion sobre decodificacion especulativa: sirve como referencia reproducible de cuantizacion PTQR con metricas de aceptacion, KL y acuerdo greedy publicadas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio respecto al drafter original (trayectorias de validacion) | 0,004551 antes; 0,003845 despues |
| Acuerdo greedy con el drafter original | 81/84 antes; 79/84 despues |
| Coincidencia de argmax con el objetivo (84 posiciones) | 40 original; 41 PTQR |
| KL objetivo-a-borrador a temperatura 1 | 2,3275 original; 2,3271 PTQR |
| Variacion total media | 0,5735 original; 0,5731 PTQR |
| Tokens emitidos por ronda (mediana) | 2,57 |
| Propuestas aceptadas | 22,4% |
| Throughput con solapamiento completo, 8 flujos, 4x MI100 a 105 W | 109,1 tok/s agregados; 188,2 ms por ronda |
| Throughput en ejecucion PCIe nativa, 8 flujos calientes | 104,4 tok/s agregados |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es evaluable de forma independiente.

## Requisitos de hardware

- VRAM para inferencia: menos de 1 GB para los pesos del drafter en INT8; hay que sumar la cache KV compartida y el modelo objetivo Hy4-flash.
- GPU validadas: AMD MI100 con ROCm, en configuracion de cuatro tarjetas; la receta limita cada una a 105 W.
- GPU consumer: no hay validacion publicada en RTX 4090 ni en otras consumer; el modelo esta orientado a ROCm.
- Despliegue: vLLM con el metodo de especulacion dfly; el launcher del objetivo configura el directorio del drafter (variable DRAFT_MODEL_DIR) y los ajustes de KV INT8 agrupada.
- Interconexion: las mediciones PCIe usaron transferencias RCCL escalonadas por host; no se midieron transferencias peer directas en sistemas sin puentes XGMI.
- Latencia: 188,2 ms por ronda en el escenario de ocho flujos con cuatro MI100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-DFly2-PTQR-INT8 (este) | 845,7 M | hereda del objetivo | Drafter especulativo INT8 | Tencent Hy 1.0 | Hugging Face, requiere objetivo |
| Drafter DFly2 original de Hy4-flash | no disponible | hereda del objetivo | Drafter especulativo en precision original | Tencent Hy 1.0 | Incluido con tencent/Hy4-flash |
| Hy4-flash-INT4-NeUQI (objetivo) | no disponible | no disponible | Modelo generativo objetivo | Tencent Hy 1.0 | Hugging Face |

No se dispone de datos publicados de otros drafters cuantizados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo Hy4-flash y sus estados compartidos no produce salidas utiles.
- La cuantizacion introduce una ligera perdida de fidelidad: el acuerdo greedy con el drafter original baja de 81/84 a 79/84 tras PTQR.
- La tasa de aceptacion medida es del 22,4%, relativamente baja, lo que limita la ganancia de velocidad frente a un drafter sin cuantizar.
- Las metricas de rendimiento provienen de un unico entorno AMD MI100; no hay validacion en NVIDIA ni en GPU consumer.
- No se midieron transferencias PCIe peer directas en sistemas sin puentes XGMI, por lo que el rendimiento en esos hosts es incierto.
- La licencia Tencent Hy 1.0 impone condiciones especificas para uso comercial; hay que revisar LICENSE y NOTICE antes de desplegar.
- Riesgo de sesgos y alucinacion: no evaluado de forma independiente para este drafter; hereda los del modelo objetivo.
- Idiomas soportados no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voodooquant/Hy4-flash-DFly2-PTQR-INT8-W8A8-GS128
- Modelo objetivo: https://huggingface.co/voodooquant/Hy4-flash-INT4-NeUQI
- Modelo base original: https://huggingface.co/tencent/Hy4-flash
- Seccion DFly2 del modelo base: https://huggingface.co/tencent/Hy4-flash#dfly2-for-speculative-decoding
- Receta de servicio en MI100: https://github.com/curvedinf/int8-vllm/blob/main/docs/recipes/hy4-flash.md
- Metricas de entrenamiento y referencia: dfly-training.json (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
- Aviso legal: NOTICE (en el repositorio del modelo)
