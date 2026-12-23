# Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit

## Resumen

DeepSeek-R1-Distill-Qwen-7B-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon del modelo DeepSeek-R1-Distill-Qwen-7B, un modelo de razonamiento de 7.600 millones de parametros obtenido por destilacion del modelo DeepSeek-R1 sobre la base Qwen2.5-7B. La conversion la publica Outlier-Ai, un equipo que desarrolla una aplicacion de escritorio para ejecutar modelos abiertos en local en macOS y Windows, y no modifica los pesos originales: solo cambia el formato en disco a safetensors MLX 4-bit con grupo de cuantizacion de tamano 64 y simetria.

El interes de esta ficha esta en que permite ejecutar un modelo de razonamiento con cadena de pensamiento en un Mac con Apple Silicon (series M1 a M4) sin conexion a la nube y sin GPU dedicada, usando la libreria mlx-lm. El modelo conserva la licencia MIT del modelo base, lo que facilita su uso comercial, y declara soporte para diez idiomas, entre ellos el castellano.

El repositorio ocupa 4,3 GB y esta pensado para inferencia local con `mlx-lm` 0.31.x o superior. No se trata de un modelo nuevo entrenado por Outlier, sino de un artefacto de distribucion: la arquitectura, el entrenamiento y las capacidades son las del modelo destilado original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (modelo base: DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.600 millones (7B, segun el nombre del modelo base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit MLX, grupo de tamano 64, simetrica |
| Idiomas soportados | Ingles, chino, frances, espanol, portugues, aleman, ruso, japones, coreano y arabe |
| Licencia | MIT |
| Formato de pesos | Safetensors (MLX 4-bit), con `config.json`, tokenizer y `chat_template.jinja` |
| Libreria de inferencia | mlx-lm 0.31.x |
| Tamano del repositorio | 4,3 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-7B |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2, un transformer decoder-only con atencion por ventanas deslizantes y atencion completa combinadas, sobre el que se aplico un proceso de destilacion a partir de DeepSeek-R1. En la destilacion, el modelo grande de razonamiento genera trazas de cadena de pensamiento y respuestas que se usan como datos de supervision para ajustar el modelo pequeno. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

El unico cambio tecnico introducido por Outlier-Ai respecto al modelo original es el formato en disco: cuantizacion de 4 bits en MLX con grupo de 64 y cuantizacion simetrica, manteniendo el tokenizer y la plantilla de chat del modelo base. La cuantizacion a 4 bits reduce el peso del modelo a aproximadamente 4,3 GB, lo que permite cargarlo en memoria unificada de equipos Apple Silicon con 8 GB o mas. No se han documentado innovaciones adicionales como decodificacion especulativa o atencion lineal en esta conversion.

## Capacidades

- Generacion de texto con razonamiento explicito mediante cadena de pensamiento, usando etiquetas think para delimitar el bloque de razonamiento.
- Resolucion de problemas matematicos y de logica en varios pasos, segun los ejemplos de la model card (problemas de palabras, cuadros logicos, calculo de velocidades).
- Generacion de codigo y soporte de function calling, segun las etiquetas del repositorio.
- Conversacion multi-turno con plantilla de chat incluida (`chat_template.jinja`).
- Multilingue en diez idiomas declarados: ingles, chino, frances, espanol, portugues, aleman, ruso, japones, coreano y arabe.
- Ejecucion completamente local y sin conexion en macOS con Apple Silicon, mediante Metal y MLX.
- No se declaran capacidades de vision, audio ni modo de pensamiento configurable mas alla de la cadena de pensamiento propia del modelo.

## Casos de uso

- Asistente de razonamiento offline en un MacBook: el modelo puede resolver problemas matematicos y logicos paso a paso sin enviar datos a la nube, gracias a que los pesos caben en memoria unificada de 8 GB o mas y la licencia MIT permite uso comercial.
- Automatizacion de atencion al cliente en local: la plantilla de chat y el soporte multilingue en diez idiomas permiten gestionar conversaciones multi-turno en castellano, ingles, frances o aleman dentro de una aplicacion de escritorio sin coste de API.
- Generacion y revision de codigo en el portatil del desarrollador: el modelo soporta function calling y puede integrarse en scripts de mlx-lm para explicar fragmentos, generar pruebas unitarias o revisar cambios antes de hacer commit.
- Prototipado de agentes con razonamiento multi-paso: las trazas de cadena de pensamiento permiten inspeccionar el proceso de decision del modelo en tareas de planificacion sencilla y depuracion de prompts.
- Educacion y tutoria: los ejemplos de la model card (problemas de palabras, cuadros logicos) muestran un uso directo como tutor que explica el razonamiento matematico y logico a estudiantes, con la ventaja de funcionar sin conexion en aulas o entornos con privacidad estricta.
- Procesamiento de documentos confidenciales en local: al ejecutarse integramente en el equipo con Metal y sin llamadas externas, es adecuado para resumir o analizar textos sensibles que no pueden salir de la organizacion.
- Evaluacion comparativa de cuantizaciones: investigadores que quieran medir la degradacion de calidad entre el modelo original en bf16 y esta version 4-bit pueden cargar ambos con mlx-lm y ejecutar el mismo conjunto de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los numeros que aparecen en el repositorio proceden de experimentos internos de Outlier y no de pruebas de lanzamiento, y no incluye tablas de MMLU, HumanEval, GSM8K ni similares para esta conversion.

## Requisitos de hardware

- VRAM o memoria unificada estimada: alrededor de 4,3 GB solo para los pesos en 4 bits, mas overhead de contexto y cache KV; en la practica se recomienda un minimo de 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con Metal, es decir, chips de las series M1, M2, M3 y M4 en MacBook Air, MacBook Pro, Mac mini y Mac Studio. No esta pensado para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y 8 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm 0.31.x (linea de comandos y API de Python), y la aplicacion Outlier para macOS y Windows, aunque la model card aclara que esta conversion no se distribuye dentro de la app Outlier.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit | 7B | No disponible | MLX 4-bit safetensors | MIT | Hugging Face, 999 descargas |
| Outlier-Ai/DeepSeek-R1-Distill-Qwen-14B-MLX-4bit | 14B | No disponible | MLX 4-bit safetensors | No disponible | Hugging Face, 1.087 descargas |
| Outlier-Ai/DeepSeek-R1-Distill-Llama-8B-MLX-4bit | 8B | No disponible | MLX 4-bit safetensors | No disponible | Hugging Face, 1.148 descargas |
| Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit | 32B | No disponible | MLX 4-bit safetensors | No disponible | Hugging Face, 1.353 descargas |

Las tres alternativas son conversiones del mismo equipo sobre otros modelos destilados de DeepSeek-R1: la version de 14B y la de 32B ofrecen mas capacidad a cambio de mas memoria, y la de Llama-8B es de tamano similar pero con arquitectura Llama. No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision respecto al modelo original en bf16; no se han publicado mediciones de esa degradacion para esta conversion concreta.
- El modelo es una destilacion de 7B de DeepSeek-R1, por lo que su capacidad de razonamiento es inferior a la de los modelos destilados de mayor tamano (14B y 32B) y mucho menor que la del DeepSeek-R1 completo.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas factuales y con contextos largos; la cadena de pensamiento no garantiza correccion.
- La longitud de contexto no esta documentada en la informacion disponible, por lo que no se debe asumir un valor concreto en produccion.
- El soporte multilingue se declara en diez idiomas, pero no hay evaluaciones publicadas de calidad por idioma; el castellano figura en la lista sin datos de rendimiento.
- Solo funciona en Apple Silicon con MLX; no es desplegable en GPUs NVIDIA, AMD ni en servidores Linux convencionales sin reconvertir los pesos.
- La model card incluye texto promocional de la aplicacion Outlier con ofertas de suscripcion; esa informacion no afecta a la licencia del modelo, que hereda MIT del modelo base, pero conviene verificarla en la model card del modelo original.
- El recuento de parametros del repositorio no esta verificado por la plataforma; el dato de 7B procede del nombre y del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Conversion de 14B: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-14B-MLX-4bit
- Conversion de 32B: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit
- Conversion de Llama-8B: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Llama-8B-MLX-4bit
- Aplicacion Outlier: https://outlier.host/
- Datos de benchmarks de Outlier: https://outlier.host/data/
