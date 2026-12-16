# philipjohnbasile/wisp-coder-110m

## Resumen

wisp-coder-110m es un modelo de lenguaje pequeno especializado en autocompletado de codigo mediante *fill-in-the-middle* (FIM), desarrollado por Philip John Basile dentro del proyecto Wisp Science Lab. El modelo se entrena desde cero con un tronco de 100,7 millones de parametros y un modulo adicional de prediccion multi-token (MTP) que eleva el total a 108,2 millones. Su ventana de contexto es de 2.048 tokens.

La propuesta es deliberadamente acotada: en lugar de competir como asistente generalista, el modelo cubre el hueco entre lineas de codigo usando tanto el prefijo como el sufijo del fichero, un caso de uso habitual en editores e IDE. Incorpora un modulo MTP pensado para decodificacion especulativa, aunque el propio autor no reclama mejoras de velocidad en produccion.

Es relevante para desarrolladores que necesitan un completado local de baja huella de memoria (aproximadamente 201 MB en BF16 para los pesos del tronco) en CPU o Apple Silicon via MLX, con licencia Apache-2.0. No dispone de ajuste conversacional ni de capacidades de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama con modulo MTP (multi-token prediction) |
| Parametros totales | 108,2 M (100,7 M de tronco + modulo MTP) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Codigo (sin idiomas naturales declarados) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB); runtime de referencia en MLX para el modulo MTP |

## Arquitectura y entrenamiento

El tronco sigue una arquitectura transformer decoder-only compatible con la clase `AutoModelForCausalLM` de Transformers y con MLX-LM, con tokenizador y pesos publicados bajo revision fijada. Sobre ese tronco se anade un modulo de prediccion multi-token (MTP) que permite predecir varios tokens por paso, orientado a decodificacion especulativa. Los tokens especiales de FIM son `fim_prefix`, `fim_suffix` y `fim_middle`, con orden de prompt PSM (prefix-suffix-middle).

El modelo se entrena desde cero (step zero) por Philip John Basile. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles. El modulo MTP solo se activa con el runtime de referencia empaquetado en MLX: los cargadores genericos de Transformers no lo activan, por lo que en esos entornos se ejecuta unicamente el tronco.

## Capacidades

- Autocompletado de codigo fill-in-the-middle: predice el fragmento intermedio a partir del prefijo y el sufijo del fichero.
- Generacion de texto de codigo en modo causal estandar (sin FIM).
- Prediccion multi-token mediante el modulo MTP en el runtime MLX de referencia.
- Ejecucion en CPU con PyTorch y en Apple Silicon via MLX.
- Compatibilidad con text-generation-inference y endpoints compatibles segun los tags del repositorio.
- No dispone de ajuste para chat ni de modo conversacional.
- No se declaran capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.
- Soporte multilingue limitado al dominio del codigo; no hay idiomas naturales declarados.

## Casos de uso

- Autocompletado en IDE y editores: el modelo recibe el prefijo y el sufijo del fichero con los tokens FIM y rellena el hueco, que es exactamente el flujo de un asistente de edicion integrado en VS Code o Neovim.
- Relleno de funciones y bloques repetitivos: util para completar cuerpos de funciones, ramas condicionales o inicializadores cuando el contexto circundante ya define la intencion.
- Prototipado local sin GPU: con unos 201 MB en BF16 para los pesos del tronco, se puede ejecutar en CPU con PyTorch y en portatiles Apple Silicon con MLX, sin depender de servicios en la nube.
- Investigacion sobre FIM y MTP: el modelo sirve como banco de pruebas reproducible para estudiar decodificacion especulativa y prediccion multi-token en modelos de menos de 110 M de parametros.
- Generacion de codigo en entornos con restricciones de privacidad: al ejecutarse en local y bajo Apache-2.0, encaja en flujos donde el codigo fuente no puede salir de la maquina.
- Educacion y demos: el playground publicado y el tamano reducido lo hacen adecuado para talleres sobre modelos de codigo y tecnicas de completado.
- Integracion en pipelines de generacion de plantillas: puede rellenar huecos en ficheros de configuracion o esqueletos de codigo con contexto acotado a 2.048 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las comprobaciones recientes (CPU, float32, PyTorch 2.13.0 y Transformers 5.14.1, 10 de septiembre de 2026) son pruebas funcionales y no un benchmark de calidad de codigo ni de latencia. Tambien senala que la comparacion registrada de huecos cortos no establecio superioridad y que no se reclama ninguna mejora de velocidad en produccion con MTP.

## Requisitos de hardware

- Pesos del tronco: aproximadamente 201 MB en BF16 o 403 MB en FP32; el cache KV y el overhead del runtime requieren RAM adicional.
- Inferencia en CPU: viable con PyTorch 2.13.0 y Transformers 5.14.1, segun la configuracion validada por el autor.
- Apple Silicon: soporte via MLX; el modulo MTP requiere el runtime MLX de referencia empaquetado.
- GPU consumer: el tamano de pesos permite ejecutarlo en cualquier GPU con unos pocos GB de VRAM, aunque no se publican requisitos especificos ni cifras de latencia.
- Despliegue: Transformers, MLX-LM y text-generation-inference (tags del repositorio); no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de comparaciones publicadas en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wisp-coder-110m | 108,2 M (con MTP) | 2.048 | Apache-2.0 | Hugging Face, MLX |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Contexto maximo de 2.048 tokens, insuficiente para ficheros grandes o conversaciones largas.
- Calidad de completado limitada, segun el propio autor.
- Sin ajuste conversacional: no es un asistente de chat.
- El modulo MTP no se activa con cargadores genericos; solo con el runtime MLX de referencia.
- El autor no reclama superioridad frente a la comparacion de huecos cortos ni mejoras de velocidad en produccion con MTP.
- Riesgo de alucinacion de codigo y de sugerencias incorrectas: la model card recomienda revisar las sugerencias antes de usarlas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft.
- Las pruebas funcionales publicadas son de CPU en float32 y no constituyen una evaluacion de calidad ni de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/philipjohnbasile/wisp-coder-110m
- Playground (Space): https://huggingface.co/spaces/philipjohnbasile/wisp-coder-demo
- Coleccion Wisp family: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
- Wisp Science Lab: https://wisp.science/
- Pagina de modelos: https://wisp.science/models/
- Edicion posterior Wisp-2.1-1.5B-Pro MLX: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX
- Edicion posterior Wisp-2.1-1.5B-Pro BF16: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Playground Wisp 2.1: https://huggingface.co/spaces/philipjohnbasile/wisp-2-1-demo
