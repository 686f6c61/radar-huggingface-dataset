# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-opd1760-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-opd1760-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El adaptador se entrena para especializar al modelo en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas son irrelevantes, un comportamiento critico para evitar llamadas erroneas en pipelines de agentes.

El entrenamiento combina dos fases: primero 14.000 actualizaciones de supervised fine-tuning (SFT) sobre el dataset uygarkurt/xlam-tool-calling-mixed, y despues 1.760 actualizaciones de on-policy distillation (OPD) usando Qwen2.5-3B-Instruct como profesor congelado. El estudiante aprende de las probabilidades por token del profesor sobre sus propias respuestas generadas. Todo el ciclo de entrenamiento se completo en 2,8 horas de tiempo de bucle, lo que lo hace relevante como demostracion de especializacion de un modelo pequeno en una GPU de consumo.

El modelo base es un transformer decoder-only de 0,5B parametros con 32.768 tokens de contexto. El adaptador ocupa un repositorio de 0,0 GB (pesos LoRA de baja magnitud) y esta pensado para cargarse sobre el modelo base original sin necesidad del adaptador SFT intermedio. La licencia no esta declarada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 0,5B (modelo base); adaptador LoRA de rango bajo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; admite cuantizacion del base en GGUF/AWQ via herramientas externas) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft, transformers |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Profesor (OPD) | Qwen/Qwen2.5-3B-Instruct |
| Dataset | uygarkurt/xlam-tool-calling-mixed |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar, RoPE y GQA (grouped query attention) en las capas que corresponden al modelo base. El adaptador LoRA introduce matrices de baja magnitud en las proyecciones del transformer, sin modificar la arquitectura subyacente. El contexto maximo heredado es de 32.768 tokens.

El entrenamiento se realizo en dos etapas sobre el dataset mixto de tool calling. La primera etapa aplica 14.000 actualizaciones de SFT (2,2 horas). La segunda etapa continua ese adaptador con 1.760 actualizaciones de OPD (0,6 horas) usando Qwen2.5-3B-Instruct como profesor congelado: el estudiante genera respuestas y aprende a partir de las distribuciones de probabilidad del profesor sobre esos mismos tokens. El objetivo declarado es ensenar tool calling estructurado y abstencion ante herramientas irrelevantes. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion detallada del dataset mixto.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling / function calling estructurado: emision de llamadas con nombre de funcion y argumentos en formato parseable.
- Abstencion ante herramientas irrelevantes: el adaptador aprende a no emitir una llamada cuando ninguna de las funciones ofrecidas es adecuada.
- Razonamiento de un solo turno en tareas de function calling (BFCL single-turn).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se declaran capacidades de vision, audio, thinking mode ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Enrutamiento de herramientas en asistentes: el adaptador decide que funcion invocar entre un conjunto ofrecido y se abstiene si ninguna aplica, lo que reduce llamadas erroneas en produccion. Es adecuado por su entrenamiento explicito en relevancia e irrelevancia.
- Clasificacion de intenciones con salida estructurada: dado un catalogo de funciones, el modelo emite la llamada correspondiente o un rechazo, util para preprocesar peticiones antes de un modelo mayor.
- Filtro de seguridad en pipelines de agentes: como primera etapa barata (0,5B parametros) que descarta peticiones sin herramienta valida antes de invocar un modelo mas caro.
- Extraccion de parametros en formularios: el modelo rellena argumentos de funciones a partir de texto libre en ingles, aprovechando el formato de tool calling del dataset xLAM.
- Prototipado rapido en GPU de consumo: el adaptador se entrena y sirve en hardware modesto, util para experimentar con tecnicas de SFT + OPD sin infraestructura dedicada.
- Evaluacion de tecnicas de destilacion on-policy: sirve como referencia reproducible para comparar SFT puro frente a SFT + OPD en tareas de function calling con modelos pequenos.
- Componente de un sistema mayor: al ser un adaptador LoRA sobre Qwen2.5-0.5B, puede integrarse como modulo especializado junto a un modelo base sin duplicar pesos completos.

## Benchmarks y rendimiento

Resultados reportados en la model card (porcentajes; checkpoint SFT inicial frente a SFT + OPD):

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT inicial | SFT 14.000 | 38,04% | 18,40% | 29,02% | 82,95% | 97,76% | 56,19% | 83,33% | 66,40% | 2,2 |
| SFT + OPD (este adaptador) | OPD 1.760 | 38,48% | 17,60% | 28,10% | 74,12% | 89,08% | 60,02% | 100,00% | 11,05% | 2,8 |

Notas de la model card: xLAM ETC es exactitud exacta de llamada a herramienta; xLAM FNA es exactitud del nombre de funcion. Las puntuaciones xLAM usan el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el limite de 640 tokens de prompt. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa exactitud estricta a nivel de prompt. Las evaluaciones xLAM se hicieron con scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB de pesos; en cuantizacion de 4 bits, alrededor de 0,3-0,5 GB. El adaptador LoRA anade una fraccion minima.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente para inferencia; para entrenamiento del adaptador, una unica GPU de consumo basta segun el autor (2,8 horas de bucle).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna.
- Opciones de despliegue: transformers + peft para cargar el adaptador; llama.cpp/Ollama requieren fusionar el adaptador con el base y convertir a GGUF; vLLM y TGI admiten el modelo base con el adaptador fusionado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B | 32.768 | Tool calling + abstencion via SFT+OPD | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | Instruccion general | Apache 2.0 (modelo base) | Hugging Face |
| Qwen2.5-3B-Instruct (profesor OPD) | 3B | 32.768 | Instruccion general | Apache 2.0 (modelo base) | Hugging Face |

La comparativa se limita al ecosistema Qwen2.5 porque la informacion disponible no incluye otros adaptadores de tool calling comparables. El modelo base Qwen2.5-0.5B-Instruct tiene licencia Apache 2.0; la licencia del adaptador no esta declarada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta evaluado.
- El modelo base es de 0,5B parametros: MMLU de 38,48% y MATH-500 de 17,60% indican capacidad de razonamiento y matematicas limitada, insuficiente para tareas complejas.
- La fase OPD mejoro BFCL (56,19% a 60,02%) y Relevance (83,33% a 100%), pero empeoro xLAM ETC (82,95% a 74,12%), xLAM FNA (97,76% a 89,08%) e Irrelevance (66,40% a 11,05%). La abstencion ante herramientas irrelevantes se degrada notablemente, lo que puede provocar llamadas erroneas en produccion.
- Riesgo de alucinacion en argumentos de funciones y en nombres de herramientas, especialmente fuera del dominio del dataset de entrenamiento.
- La licencia no esta declarada: no se puede asumir uso comercial sin consultar al autor.
- El adaptador requiere cargarse sobre Qwen/Qwen2.5-0.5B-Instruct; no es un modelo autonomo.
- Las evaluaciones xLAM usan scripts propios y un split con 743 ejemplos omitidos por limite de 640 tokens de prompt, lo que limita la comparabilidad con otros resultados publicados.
- No se declaran capacidades de agentes multi-paso ni de vision; no debe asumirse que las tiene.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-opd1760-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor OPD: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio de entrenamiento: https://github.com/uygarkurt/post-training-lab
- Paper citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
