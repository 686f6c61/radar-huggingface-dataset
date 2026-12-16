# reaperdoesntknow/echo

## Resumen

**echo** es un checkpoint de lenguaje de la familia TAMELM publicado por el usuario reaperdoesntknow en Hugging Face. Se trata de un modelo de tipo `tamelm_two_axis` con 707.140.400 parametros totales, 12 capas, dimension de embedding de 1024 y una arquitectura que combina atencion enrutada (routed attention), atencion de profundidad (depth attention) y un mixture-of-experts sin descarte (dropless MoE) con 4 expertos y top-k igual a 2.

El modelo se distribuye como codigo personalizado (`custom_code`) con `modeling_tamelm.py`, lo que significa que no es una arquitectura nativa de Transformers y requiere ejecucion de codigo remoto para cargarse. Su ventana de contexto configurada es de 1024 tokens, con un vocabulario de 49152 entradas. El autor lo describe explicitamente como un modelo conceptual de investigacion, no como un modelo listo para produccion.

Su relevancia actual es limitada pero real: sirve como artefacto de estudio para quienes quieran inspeccionar implementaciones de atencion enrutada y MoE dropless en un checkpoint pequeno, y como banco de pruebas para comparar backends de atencion (`flex` frente a `dense` en el export hermano Echo_R). No hay evidencia publicada de calidad de razonamiento ni de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`): transformer con routed attention, depth attention y MoE dropless |
| Parametros totales | 707.140.400 |
| Parametros activos | no disponible (MoE con 4 expertos y top-k 2; el numero exacto de parametros activos no se publica) |
| Longitud de contexto | 1024 tokens (maximo de secuencia configurado) |
| Tipos de cuantizacion | no disponible (dtype configurado: float32; no se publican pesos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor declara que no hay licencia a nivel de repositorio) |
| Formato de pesos | safetensors |
| Capas | 12 |
| Dimension de embedding | 1024 |
| Cabezas de query | 16 |
| Cabezas key/value | 4 |
| Expertos | 4 (top-k 2) |
| Dimension oculta de experto | 4096 |
| Modo de profundidad | attention (dimension 768, 8 cabezas, 16 slots) |
| Backend de atencion | flex (FlexAttention de CUDA) |
| Backend de experto | grouped (Triton grouped-GEMM) |
| Vocabulario | 49152 |
| Version de Transformers registrada | 5.5.0 |
| Uso de cache | false |
| Tamano del repositorio | 14,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de 12 capas con dos mecanismos propietarios: atencion enrutada y atencion de profundidad. La atencion enrutada selecciona dinamicamente que posiciones atender, mientras que la atencion de profundidad opera sobre un eje adicional de "slots" (16 en esta configuracion, con dimension 768 y 8 cabezas), lo que introduce un segundo eje de mezcla de informacion distinto del eje de secuencia. La capa de alimentacion hacia delante es un MoE dropless con 4 expertos, top-k 2 y dimension oculta de 4096 por experto. El modelo usa GQA con 16 cabezas de query y 4 de key/value.

La implementacion incluye alternativas densas de referencia y aceleracion opcional mediante FlexAttention de CUDA y grouped-GEMM de Triton. El export `echo` selecciona el backend `flex`; existe un export hermano, `Echo_R`, que selecciona `dense`, pero el autor advierte que esa diferencia de configuracion no implica linaje de entrenamiento ni equivalencia entre pesos.

No se documenta receta de entrenamiento: no hay datos sobre conjuntos de entrenamiento, licencias de los datos, preprocesado, duracion, numero de tokens, optimizador, hardware ni criterios de seleccion de checkpoint. Tampoco se menciona RLHF, DPO ni ninguna fase de alineamiento. El autor indica que el repositorio no contiene un informe de evaluacion reproducible.

## Capacidades

- Generacion de texto autoregresiva causal (pipeline `text-generation`).
- Arquitectura MoE con enrutamiento top-2 sobre 4 expertos, que activa un subconjunto de parametros por token.
- Mecanismos de atencion enrutada y atencion de profundidad como innovaciones arquitectonicas a estudiar.
- Soporte de backend de atencion `flex` (FlexAttention) y alternativas densas en la misma implementacion.
- Aceleracion opcional con Triton grouped-GEMM para la capa de expertos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio, modo de razonamiento extendido ni etiquetas think.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- No hay evidencia publicada de capacidades de codigo, matematicas o razonamiento multi-paso.

## Casos de uso

- Investigacion de arquitecturas MoE: el checkpoint permite inspeccionar una implementacion funcional de MoE dropless con 4 expertos y top-k 2, util para estudiar como se distribuye la carga entre expertos y como afecta el enrutamiento a la calidad de generacion en un modelo pequeno.
- Estudio de atencion de profundidad: los 16 slots de profundidad con dimension 768 y 8 cabezas ofrecen un caso concreto para analizar si la mezcla en un segundo eje aporta algo frente a la atencion estandar en secuencias de hasta 1024 tokens.
- Comparacion de backends de atencion: al existir un export `flex` y un export hermano `dense`, se puede medir el impacto de FlexAttention frente a atencion densa en latencia y memoria con la misma configuracion base, siempre que se verifique que los pesos son comparables.
- Banco de pruebas de codigo personalizado: el repositorio incluye `modeling_tamelm.py` con `auto_map`, lo que lo convierte en un caso de estudio para revisar patrones de integracion de arquitecturas no nativas en Transformers y para auditar riesgos de `trust_remote_code`.
- Experimentos academicos de contexto corto: con 1024 tokens de ventana, es adecuado para tareas de modelado de lenguaje a nivel de documento corto o parrafo, como perplejidad en corpus pequenos o generacion de continuaciones breves en un entorno controlado.
- Evaluacion de sesgos y memorizacion en modelos pequenos: al tener 707 millones de parametros y un vocabulario de 49152, sirve como sujeto de pruebas para metodologias de auditoria de sesgo y memorizacion antes de aplicar esas metodologias a modelos mayores.
- Pruebas de despliegue con `use_cache=false`: la configuracion desactiva la cache KV, lo que lo hace util para validar pipelines de inferencia sin cache y medir el coste de recalcular atencion en cada paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el repositorio no contiene un informe de evaluacion reproducible y que no se afirman puntuaciones de benchmark, mejoras comparativas ni preparacion para produccion.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2,8 GB solo para pesos (707 millones de parametros a 4 bytes), mas activaciones y buffers de atencion; el repositorio ocupa 14,1 GB, lo que sugiere artefactos adicionales o pesos en mayor precision.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,7 GB de pesos; en 4 bits, alrededor de 0,35 GB. No se publican pesos cuantizados, por lo que habria que cuantizar el modelo uno mismo.
- GPU recomendadas: no hay recomendaciones del autor. Por tamano, el modelo cabe en GPUs consumer como RTX 3090, RTX 4090 o RTX 4080 en float32, siempre que el backend `flex` (FlexAttention de CUDA) sea compatible con la generacion de la GPU y la version de PyTorch instalada.
- El backend `flex` requiere CUDA y una version de PyTorch con FlexAttention; el backend `grouped` requiere Triton. En hardware sin soporte de FlexAttention habria que usar la alternativa densa incluida en la implementacion.
- Opciones de despliegue: no se documentan recetas validadas para vLLM, llama.cpp, Ollama ni TGI. Al ser codigo personalizado con `auto_map`, la carga requiere `trust_remote_code=True` en Transformers y fijar una revision del repositorio. No hay garantia de inferencia independiente del hardware.
- Latencia y throughput: no disponibles. La configuracion `use_cache=false` implica recalculo completo de la atencion en cada token generado, lo que penaliza el throughput en secuencias largas.

## Comparativa con modelos similares

No hay datos de rendimiento publicados para echo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas de tamano comparable en la categoria de modelos de investigacion con arquitecturas no estandar.

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| echo (reaperdoesntknow) | 707 M | 1024 | TAMELM con routed attention, depth attention y MoE dropless | no disponible | Hugging Face, codigo personalizado |
| Echo_R (mismo autor) | no disponible | no disponible | TAMELM con backend `dense` | no disponible | Hugging Face, codigo personalizado |
| Modelos transformer densos de ~700 M (referencia generica) | ~700 M | 2048-4096 tipico | Transformer denso con GQA | variable segun modelo | Hugging Face |

La comparativa con modelos de la misma categoria (MoE de investigacion con atencion modificada) no esta disponible en la informacion proporcionada. El propio autor senala que los modelos conceptuales TAMELM varian en tamano y configuracion y deben evaluarse individualmente.

## Limitaciones y advertencias

- Licencia no declarada: el autor indica que no hay licencia a nivel de repositorio y que no se infiere ninguna de un backbone, framework o dependencia. Antes de redistribuir o desplegar hay que confirmar los terminos con el propietario del repositorio.
- Codigo personalizado: la carga requiere ejecucion de codigo remoto (`modeling_tamelm.py` mediante `auto_map`). Hay que revisar la implementacion antes de habilitar `trust_remote_code` y fijar una revision del repositorio para reproducibilidad.
- Sin receta de entrenamiento ni evaluacion: no hay datos de conjuntos de entrenamiento, licencias de datos, numero de tokens, hardware ni criterios de seleccion de checkpoint. No se puede evaluar la procedencia de los datos ni el riesgo de memorizacion.
- Sin benchmarks: no hay puntuaciones de MMLU, HumanEval, GSM8K ni similares. No se afirma capacidad de razonamiento ni de generacion de codigo.
- Ventana de contexto de 1024 tokens: el autor advierte que un limite configurado no es evidencia de calidad en contexto largo. Las tareas que requieran documentos extensos no son adecuadas.
- `use_cache=false`: la configuracion desactiva la cache KV, lo que incrementa el coste computacional por token generado.
- Idiomas no declarados: no se puede asumir cobertura multilingue ni calidad en castellano.
- Riesgo de alucinacion, sesgo y contenido inseguro: el autor recomienda evaluar precision, sesgo, memorizacion y seguridad para la aplicacion concreta antes de usar las salidas, y no confiar en ellas sin verificacion independiente para decisiones consecuentes.
- Compatibilidad de backends dependiente del entorno: FlexAttention y Triton grouped-GEMM requieren versiones concretas de runtime, hardware y paquetes. No hay receta de carga y generacion validada de extremo a extremo.
- Sin garantia de preparacion para produccion: el autor lo describe como modelo conceptual de investigacion.
- La version de Transformers registrada (5.5.0) es metadato de export, no un lockfile de dependencias probado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/echo
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/echo/tree/main
- Configuracion publicada: https://huggingface.co/reaperdoesntknow/echo/blob/main/config.json
- Implementacion del modelo: https://huggingface.co/reaperdoesntknow/echo/blob/main/modeling_tamelm.py
