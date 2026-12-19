# OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-MLX-4bit

## Resumen

OpenInline TypeScript FIM 7B MLX-4bit es una cuantizacion en 4 bits del modelo Qwen2.5-Coder-7B-TypeScript-FIM-BF16 de OpenInline, un ajuste fino del Qwen2.5-Coder-7B orientado a generacion de codigo en modo fill-in-the-middle (FIM) para TypeScript y TSX. El modelo recibe codigo antes y despues de la posicion del cursor mediante marcadores FIM nativos de Qwen y devuelve la insercion en el hueco, lo que lo hace directamente utilizable en extensiones de autocompletado inline dentro del editor.

La distribucion concreta de esta ficha es el artefacto MLX con pesos afines de 4 bits en grupos de 64, pensado para inferencia local en Apple silicon (Mac con chip M). El repositorio ocupa 4,3 GB y contiene un unico `model.safetensors` de 4,28 GB. El adaptador LoRA del ajuste ya esta fusionado en los pesos, por lo que no se necesita cargar ningun adaptador adicional.

Su relevancia practica radica en que permite autocompletado de codigo TypeScript sin salida a la nube ni suscripcion, con un formato de prompt estandar (FIM) y soporte nativo en el runtime `mlx-lm`. El autor publica tambien variantes BF16, MLX-8bit, GGUF y LoRA, y una extension de VS Code (OpenInline) que consume estos modelos a traves de un servidor local compatible con `/v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-Coder-7B) |
| Parametros totales | 7B (heredados del modelo base; recuento no verificado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit afino en grupos de 64 (MLX); el autor publica tambien BF16, MLX-8bit y GGUF |
| Idiomas soportados | No disponibles (orientado a codigo TypeScript/TSX; el modelo base Qwen2.5-Coder es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1 archivo `model.safetensors` de 4,28 GB |

Datos adicionales del repositorio: ID `OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-MLX-4bit`, version `v0.1.0`, libreria `mlx`, pipeline `text-generation`, dataset de ajuste `OpenInline/OpenInline-FIM`, modelo base `OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-BF16` con relacion `quantized`.

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B, un transformer decoder-only de la familia Qwen2, y ha sido ajustado (fine-tuning) por OpenInline sobre el dataset `OpenInline/OpenInline-FIM` para especializarlo en fill-in-the-middle de TypeScript y TSX. El ajuste se realizo como LoRA y posteriormente se fusiono en los pesos BF16; la variante MLX-4bit es una cuantizacion posterior de esos pesos fusionados, con cuantizacion afino de 4 bits en grupos de 64.

El prompt utiliza los marcadores FIM nativos de Qwen: `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`, de modo que el prefijo y el sufijo rodean la posicion del cursor. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Si documenta una evaluacion de desarrollo sobre 2.256 casos de TypeScript y TSX con su metrica propia OQS (OpenInline Quality Score), y verificaciones de formato sobre 720 prompts por build.

## Capacidades

- Generacion de codigo TypeScript y TSX en modo fill-in-the-middle (completado en el hueco entre prefijo y sufijo).
- Autocompletado inline para editores: inserciones naturales, completado de identificadores existentes y respeto de hechos soportados en el contexto.
- Formato de prompt estandar FIM de Qwen, compatible con runtimes `mlx-lm` y con servidores compatibles con la API `/v1` (por ejemplo oMLX).
- Integracion con la extension de VS Code OpenInline, que expone ajustes separados para `typescript` y `typescriptreact`.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Inferencia local en Apple silicon sin dependencia de servicios en la nube.
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Autocompletado inline en VS Code: el modelo se conecta a un servidor local (oMLX u otro compatible con `/v1`) y la extension OpenInline envia prefijo y sufijo con marcadores FIM; la sugerencia se acepta con Tab. Es el caso de uso principal para el que se diseno el modelo.
- Edicion asistida en proyectos TypeScript grandes: al recibir codigo antes y despues del cursor, el modelo completa expresiones, argumentos o bloques sin necesidad de reescribir el archivo completo.
- Completado de JSX/TSX en componentes React: el ajuste cubre TSX explicitamente y el autor documenta un ajuste `Model for typescriptreact` en la extension para este escenario.
- Entornos con requisitos de privacidad: al ejecutarse en local sobre Apple silicon, el codigo no sale de la maquina, lo que encaja en equipos con politicas de confidencialidad.
- Prototipado y desarrollo sin conexion: util en portatiles Mac sin acceso a red o con cuotas de API restringidas.
- Evaluacion de pipelines de autocompletado: el autor publica checks reproducibles (720 prompts por build) y una metrica OQS sobre 2.256 casos de desarrollo, utiles como referencia para comparar configuraciones propias.
- Integracion en herramientas de revision o generacion de tests: el formato FIM permite insertar codigo en huecos definidos por el usuario, aunque el modelo esta optimizado para completado corto en editor, no para generacion de archivos completos.

## Benchmarks y rendimiento

El autor publica dos conjuntos de resultados. El primero es una comparativa de desarrollo (OQS, escala 0-100; OQS-250 solo cuenta decisiones correctas en menos de 250 ms) sobre 2.256 casos de TypeScript y TSX, comparando el modelo ajustado en MLX 8-bit con su base:

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 51.9 | 46.4 |
| TypeScript v0.1.0 | 60.0 | 53.9 |

El segundo es una verificacion de formato sobre 720 prompts por build con filtros del editor OpenInline, usando MLX con la precision correspondiente:

| Run | Natural /240 | Supported facts /160 | Intact /96 | Existing name /48 | Missing /80 |
|---|---:|---:|---:|---:|---:|
| Base | 78 | 42 | 65 | 43 | 0 |
| MLX-4bit | 85 | 63 | 83 | 36 | 4 |

Notas del autor: el decodificador en streaming de MLX omitio en ocasiones un espacio inicial; los emparejamientos exactos naturales fueron 85/240 tanto en el stream original como tras restaurar un espacio verificado en la reproduccion. La tabla reporta el stream original. En una panel fresco independiente, la mejora ponderada de TS2 fue de 2,85 puntos (intervalo del 95 %: 0,09 a 5,71). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en Apple silicon (MLX): el repositorio pesa 4,3 GB y el archivo de pesos 4,28 GB, por lo que el modelo cabe en Mac con al menos 8 GB de memoria unificada, aunque 16 GB o mas es recomendable para dejar margen al sistema y al editor.
- No es un formato ejecutable en GPU NVIDIA/AMD con CUDA o ROCm; para esas plataformas el autor ofrece la variante GGUF.
- gpu recomendadas: no aplica a esta variante; en Apple silicon, cualquier chip de la serie M con memoria unificada suficiente. El autor menciona pruebas en un Mac Studio con oMLX 0.8.5 y OpenInline 0.11.0.
- Opciones de despliegue: `mlx-lm` (carga directa y `stream_generate`), servidor oMLX con endpoint `/v1`, y la extension de VS Code OpenInline como cliente. Para otras plataformas, usar las variantes GGUF, BF16 o MLX-8bit del mismo autor.
- Latencia y throughput: el autor reporta que los tiempos dependen del dispositivo y del runtime y no publica cifras de tokens por segundo; la metrica OQS-250 sugiere que el objetivo de diseno es responder en menos de 250 ms por decision en el hardware de referencia.
- La cuantizacion de 4 bits puede alterar completados individuales; el autor recomienda preferir 8 bits cuando la memoria lo permita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| OpenInline TypeScript FIM 7B MLX-4bit (este) | 7B | No disponible | FIM TypeScript/TSX, cuantizado 4-bit | Apache 2.0 | MLX safetensors |
| OpenInline TypeScript FIM 7B MLX-8bit | 7B | No disponible | FIM TypeScript/TSX, cuantizado 8-bit | Apache 2.0 | MLX safetensors |
| OpenInline TypeScript FIM 7B BF16 | 7B | No disponible | FIM TypeScript/TSX, precision completa | Apache 2.0 | safetensors |
| OpenInline TypeScript FIM 7B GGUF | 7B | No disponible | FIM TypeScript/TSX, multiplataforma | Apache 2.0 | GGUF |
| Qwen2.5-Coder-7B (base) | 7B | No disponible en la informacion | Codigo general, sin ajuste FIM especifico de TypeScript | Apache 2.0 | safetensors / GGUF |

En la evaluacion OQS de desarrollo del autor, el modelo ajustado obtiene 60,0 frente a 51,9 del Qwen2.5-Coder base, y 53,9 frente a 46,4 en OQS-250. No hay datos comparativos publicados en la informacion disponible frente a otros modelos de autocompletado de codigo de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen2.5-Coder hereda los sesgos del modelo base y de su dataset de codigo.
- Riesgo de alucinacion en hechos faltantes: en la verificacion del autor, el modelo acierta 4 de 80 casos de informacion ausente (frente a 0 de 80 del base), es decir, tiende a adivinar cuando falta contexto.
- El autor advierte de que el modelo a veces devuelve un objeto en lugar de un literal en comprobaciones de transferencia JavaScript, y de que puede emitir texto extra antes de un identificador existente (36/48 en la verificacion de nombre existente).
- La cuantizacion 4-bit puede cambiar completados individuales respecto a 8 bits o BF16; se recomienda 8 bits si la memoria lo permite.
- El decodificador en streaming de MLX puede omitir un espacio inicial; conviene decodificar los IDs generados en conjunto y revisar la indentacion con el runtime propio.
- Ambito limitado: el ajuste esta orientado a TypeScript y TSX; no hay evidencia en la informacion disponible de buen rendimiento en otros lenguajes.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y conservacion de avisos; no se documentan restricciones adicionales.
- El modelo esta pensado para completado corto en editor, no para generacion de archivos completos ni tareas de razonamiento largo.
- La longitud de contexto no esta documentada en la informacion disponible; no asumir ventanas largas sin verificar el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-MLX-4bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-LoRA
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-MLX-8bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Checksums del repositorio: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-TypeScript-FIM-MLX-4bit/blob/main/SHA256SUMS
- Documentacion de OpenInline: https://docs.openinline.dev/
- Guia de oMLX: https://docs.openinline.dev/providers/omlx/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Metrica OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension de VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
