# tnguyen2002/textcraft-qwen3.5-4b-mlx

## Resumen

Textcraft-qwen3.5-4b-mlx es la version en formato MLX (bf16, sin cuantizar) del modelo textcraft-qwen3.5-4b, un ajuste fino de Qwen3.5 de 4B parametros especializado en convertir descripciones en lenguaje natural en programas Python escritos en el DSL de construccion de textcraft. Al ejecutar ese programa se genera una estructura construible en Minecraft, lo que convierte al modelo en un puente entre una peticion textual y una representacion procedural de bloques.

El modelo lo publica el usuario tnguyen2002 y esta pensado especificamente para Apple Silicon: la libreria es mlx-lm y los pesos se han convertido con `mlx_lm convert` sin cuantizacion, de ahi que el repositorio ocupe 8,4 GB para 4.205.749.760 parametros. El ajuste fino incluye una fase de DPO (etiqueta dpo) sobre el modelo base, orientada a mejorar la calidad de las construcciones generadas.

Su relevancia es acotada pero clara: no es un modelo de proposito general, sino una herramienta de dominio especifico para generacion de codigo estructurado en un DSL con restricciones de tamano (por ejemplo, cajas de 16x16x16 bloques). Para desarrolladores que trabajen en mods, herramientas de construccion asistida o investigacion sobre code generation con lenguajes restringidos, ofrece un caso de uso muy concreto con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5), ajustado con DPO; pesos convertidos a MLX |
| Parametros totales | 4.205.749.760 (4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 sin cuantizar en este repositorio; el modelo base podria admitir otras conversiones, no confirmado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only heredado de Qwen3.5 con aproximadamente 4,2B parametros. Sobre esa base, el autor aplica un ajuste fino supervisado y una etapa de DPO (Direct Preference Optimization), segun las etiquetas del repositorio. El objetivo del entrenamiento es la generacion de programas en el DSL de textcraft, un lenguaje especifico de dominio documentado en el repositorio GitHub del proyecto (dsl/spec.md). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros del DPO.

La innovacion tecnica principal no esta en la arquitectura sino en el formato de salida: el modelo produce codigo Python que, al ejecutarse, genera una estructura de Minecraft, con restricciones explicitas de tamano comunicadas en el prompt (por ejemplo, "maximum edge 16 blocks"). La version MLX se ha convertido con `mlx_lm convert` sin cuantizacion, lo que preserva los pesos en bf16 y esta optimizado para el backend Metal de Apple Silicon. La model card muestra el uso de `enable_thinking=False` en la plantilla de chat, lo que sugiere que el modelo base dispone de modo de razonamiento con etiquetas think, desactivado por defecto en este flujo.

## Capacidades

- Generacion de codigo Python en el DSL de textcraft a partir de descripciones textuales de construcciones.
- Traduccion de requisitos de construccion (tipo de estructura, materiales, limites de tamano) a programas ejecutables.
- Generacion de estructuras de Minecraft mediante ejecucion del programa resultante.
- Ajuste por preferencias (DPO) orientado a la calidad de las construcciones generadas.
- Soporte de plantilla de chat con opcion de modo thinking (etiquetas think) desactivable.
- Capacidades generales de Qwen3.5 de 4B presumiblemente heredadas (generacion de texto, codigo), aunque no documentadas en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Generacion asistida de construcciones en Minecraft: un usuario describe "una torre de vigilancia de piedra con tejado de madera" y el modelo emite el programa DSL que, ejecutado, coloca los bloques. Es el caso de uso central y para el que fue entrenado.
- Herramientas de modding y plugins: integracion del modelo en un servidor de construccion (el repositorio incluye `python -m mc.server --backend mlx --mlx-model <path>`) para que jugadores generen estructuras por chat dentro del juego.
- Investigacion en code generation con DSL: el modelo sirve como caso de estudio de ajuste fino y DPO sobre un lenguaje restringido con restricciones de tamano verificables, util para comparar tecnicas de alineacion en dominios cerrados.
- Prototipado en Apple Silicon: al estar en formato MLX bf16, permite experimentar localmente en un Mac con memoria unificada suficiente sin depender de GPUs CUDA ni de servicios en la nube.
- Generacion de datasets sinteticos de construcciones: ejecutar el modelo en bucle con descripciones variadas para producir pares (descripcion, programa DSL) que alimenten otros entrenamientos o pruebas de validadores.
- Educacion y demos: mostrar de forma tangible como un LLM de 4B puede producir codigo estructurado y verificable, con un resultado visual inmediato en Minecraft.
- Validacion de DSL y tooling: usar las salidas del modelo para probar el parser, el validador de limites de tamano y el servidor de construccion del proyecto textcraft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: al estar en bf16 sin cuantizar, los 4,2B parametros ocupan aproximadamente 8,4 GB de pesos; se necesita memoria adicional para el contexto y el runtime de MLX.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4) con memoria unificada suficiente; se recomienda al menos 16 GB para margen comodo, y 32 GB o mas para contextos largos.
- GPU CUDA: este repositorio concreto esta en formato MLX y no es directamente utilizable en GPUs NVIDIA; para CUDA habria que usar el modelo base o reconvertir pesos.
- Cabe en consumer GPU: no aplica a este repositorio por el formato MLX; en el modelo base, un 4B en bf16 requiere en torno a 8-9 GB de VRAM, por lo que cabria en RTX 4090 (24 GB) y probablemente en GPUs de 12 GB con cuantizacion.
- Opciones de despliegue: mlx-lm (libreria declarada), con `load` y `generate`; el repositorio GitHub del proyecto incluye un servidor de construccion con backend MLX. Otras opciones como vLLM, llama.cpp o Ollama no estan documentadas para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| textcraft-qwen3.5-4b-mlx | 4,2B | no disponible | DSL textcraft / Minecraft | apache-2.0 | MLX safetensors |
| textcraft-qwen3.5-4b (base) | 4,2B | no disponible | DSL textcraft / Minecraft | apache-2.0 | safetensors |
| Qwen3.5 4B (modelo de partida) | ~4B | no disponible | Proposito general | no disponible | safetensors |

No se dispone de datos de rendimiento comparado entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy especifico: fuera de la generacion de programas en el DSL de textcraft su calidad no esta documentada y probablemente sea inferior a la del modelo base.
- Solo ingles declarado; las peticiones en castellano pueden degradar la calidad de la salida.
- Riesgo de alucinacion en el DSL: puede generar llamadas a funciones inexistentes o construcciones que no respeten los limites de tamano indicados en el prompt.
- La salida debe validarse y ejecutarse en un entorno controlado, ya que es codigo Python.
- Formato MLX exclusivo: no es portable a CUDA sin reconversion; usuarios de NVIDIA deben acudir al modelo base.
- Pesos en bf16 sin cuantizar: 8,4 GB de repositorio y huella de memoria elevada para un 4B.
- Sin datos publicados de benchmarks, contexto maximo ni composicion del dataset de entrenamiento, lo que dificulta evaluar su robustez en produccion.
- Sin descargas ni likes en el momento de la ficha: proyecto muy reciente y sin validacion comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5 del que deriva.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/tnguyen2002/textcraft-qwen3.5-4b-mlx
- Modelo base en Hugging Face: https://huggingface.co/tnguyen2002/textcraft-qwen3.5-4b
- Repositorio GitHub del proyecto: https://github.com/tnguyen2002/textcraft
- Especificacion del DSL: https://github.com/tnguyen2002/textcraft/blob/main/dsl/spec.md
- Instrucciones de instalacion del servidor de construccion: https://github.com/tnguyen2002/textcraft/blob/main/mc/INSTALL.md
