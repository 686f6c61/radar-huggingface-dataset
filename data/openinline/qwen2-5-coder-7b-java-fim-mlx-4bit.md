# OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-4bit

## Resumen

OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-4bit es un checkpoint cuantizado en 4 bits para MLX, derivado de un ajuste fino (LoRA) sobre Qwen2.5-Coder-7B Base orientado a la tarea de fill-in-the-middle (FIM) en Java. Lo publica OpenInline y esta pensado para ejecutarse en Apple silicon con memoria limitada, ya que el repositorio ocupa 4,3 GB y el peso `model.safetensors` pesa 4,28 GB.

El modelo resuelve la generacion de fragmentos de codigo Java entre un prefijo y un sufijo delimitados por los tokens especiales `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`. Es relevante porque el ajuste se ha especializado en spans de identificadores, comparaciones, cadenas de metodos y expresiones de cadena, incluyendo condiciones que terminan en `null` y otras que deben continuar, un caso frecuente en asistentes de autocompletado dentro de IDE.

La ficha corresponde a la version cuantizada en 4 bits con tamano de grupo 64, convertida desde el modelo fusionado en BF16. El autor advierte explicitamente de que el modelo ofrece completions incluso cuando falta informacion en el contexto (72 de 72 casos con informacion ausente), por lo que requiere revision humana y pruebas antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base Qwen2.5-Coder-7B), ajuste LoRA para FIM en Java; cuantizacion MLX affine 4-bit con group size 64 |
| Parametros totales | 7B (modelo base Qwen2.5-Coder-7B; no se publica recuento verificado de parametros del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX affine 4-bit, group size 64 (unico formato publicado en este repo) |
| Idiomas soportados | no disponible (el ajuste y los ejemplos son de codigo Java; el modelo base es multilingue) |
| Licencia | Apache 2.0 (con terminos originales de Qwen y avisos de cambios) |
| Formato de pesos | safetensors (MLX), `model.safetensors` de 4,28 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B Base (snapshot fijado en el repositorio de Qwen) y aplica un ajuste LoRA con rango 16, alpha 32 y adaptadores en las proyecciones query, key, value y output de los ultimos 12 bloques de atencion. El entrenamiento duro 320 actualizaciones sobre 20.000 ejemplos y 277.254 posiciones de token supervisadas (incluyendo el token de fin), con semilla 702. El pool de datos proviene de extractos Java del dataset OpenInline/OpenInline-FIM, con spans seleccionados para identificadores, comparaciones, cadenas de metodos y expresiones de cadena, incluyendo condiciones que terminan en `null` y otras que deben continuar; parte de la seleccion se apoyo en un modelo mayor. Tras el ajuste, el modelo fusionado en BF16 se convirtio a MLX affine 4-bit con group size 64.

La innovacion principal es la especializacion en FIM para Java con delimitadores estandar `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`, y la conservacion del espacio inicial en la completion, algo critico para que el codigo generado encaje sintacticamente en el hueco del cursor. El autor publica un repositorio de entrenamiento con los metodos de investigacion, aunque el corpus publico por si solo no especifica la seleccion exacta ni el orden de actualizacion.

## Capacidades

- Generacion de codigo Java en modo fill-in-the-middle entre prefijo y sufijo delimitados por tokens FIM.
- Completado de identificadores, comparaciones, cadenas de metodos y expresiones de cadena con contexto a ambos lados del cursor.
- Manejo de condiciones que terminan en `null` y de condiciones compuestas que deben continuar tras el cursor.
- Preservacion del espacio inicial en la completion cuando se decodifica con los token IDs juntos.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Autocompletado en IDE para Java: el modelo recibe el codigo antes y despues del cursor con los tokens FIM y devuelve el fragmento intermedio; es adecuado porque el ajuste se ha especializado en spans de identificadores, comparaciones y cadenas de metodos, que son los huecos mas frecuentes al escribir Java.
- Relleno de expresiones y operandos faltantes: por ejemplo, completar el operando que falta en una suma o en una comparacion; el ejemplo de la model card muestra `return a +` con sufijo `;` y devuelve ` b`.
- Generacion de condiciones booleanas con `null`: util en revisiones de codigo donde hay que decidir si una condicion debe terminar en `null` o continuar; el autor reporta mejoras en condiciones compuestas (31 a 36 de 50) aunque un descenso en condiciones que terminan en `null` (40 a 35 de 50).
- Asistente de edicion de codigo en local sobre Apple silicon: con 4,28 GB de pesos en 4-bit MLX se puede ejecutar en portatiles con memoria unificada limitada, lo que permite autocompletado sin enviar codigo privado a la nube.
- Generacion de tests o fragmentos cortos a partir de contexto Java existente: el modelo produce inserciones exactas en paneles de codigo natural y fuente (646 de 1.482 y 191 de 391 en los paneles del autor), lo que sirve como borrador que luego se valida con la suite de tests.
- Pipeline de revision asistida en CI: usar el modelo para proponer completions en ficheros Java y descartar las que no compilen o no pasen tests; el autor recomienda revisar cada edicion y ejecutar las pruebas habituales.
- Prototipado de herramientas de FIM para otros lenguajes: el mismo esquema de tokens FIM y el mismo pipeline MLX se pueden reutilizar como referencia para evaluar el comportamiento del modelo base en otros dominios.

## Benchmarks y rendimiento

El autor publica una comparativa de formato entre el modelo base MLX 4-bit (sin ajuste Java) y el checkpoint MLX-4bit, con completions greedy de hasta 128 tokens reejecutadas con OpenInline 0.10.1. Las primeras cinco columnas cuentan inserciones exactas visibles; las tres ultimas cuentan ofertas no deseadas sobre codigo intacto, repeticiones severas y autocomparaciones incorrectas (menos es mejor en esas tres).

| Despliegue | Natural /210 | Short /225 | Source /779 | Evidence /144 | Total /959 | Intact offers /68 | Repeats /1.099 | Self-comparisons /1.099 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base MLX 4-bit | 83 | 192 | 500 | 71 | 603 | 12 | 3 | 0 |
| MLX-4bit | 89 | 201 | 517 | 67 | 616 | 2 | 1 | 7 |

Ademas, el autor reporta en dos paneles Java previamente usados que los exact matches naturales pasaron de 577 a 646 de 1.482 y de 182 a 191 de 391 frente al modelo sin adaptar del mismo tamano. En el segundo panel, los huecos de comparacion pasaron de 251 a 254 exactos sobre 288 y los literales booleanos de 187 a 186 exactos sobre 224. En 144 preguntas construidas que requieren evidencia del fichero circundante, los aciertos bajaron de 84 a 76, y en los 72 casos con informacion ausente ambas rutas ofrecieron texto. Las banderas de repeticion visible severa pasaron de 9 a 2 sobre 2.127 peticiones en el primer panel y de 0 a 0 sobre 999 en el segundo. Estas medidas corresponden al adaptador sobre base MLX 8-bit con OpenInline 0.10.1.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el peso `model.safetensors` ocupa 4,28 GB en 4-bit MLX; el repositorio completo mide 4,3 GB. La memoria total necesaria es superior por el contexto y los buffers de ejecucion, pero no se publica una cifra concreta.
- GPU recomendadas: el checkpoint es MLX, por lo que el destino natural es Apple silicon (M1/M2/M3/M4 con memoria unificada). No se documenta soporte para CUDA, A100, H100 ni RTX 4090 en este repositorio.
- Cabe en consumer GPU: si, en equipos Apple silicon con memoria unificada suficiente para 4,3 GB de pesos mas contexto; no se especifica el minimo exacto.
- Opciones de despliegue: `mlx_lm` (`load`, `stream_generate`, `make_sampler`) con `huggingface_hub.snapshot_download`; no se documenta vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-4bit | 7B (base) | no disponible | MLX 4-bit safetensors | Apache 2.0 | Ajuste LoRA Java FIM, solo Apple silicon |
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16 | 7B (base) | no disponible | BF16 (modelo base del repo) | Apache 2.0 | Mismo ajuste sin cuantizar; requiere mas memoria |
| Qwen/Qwen2.5-Coder-7B Base | 7B | no disponible | safetensors BF16 | Apache 2.0 | Modelo base sin ajuste Java FIM; referencia de comparacion en la model card |

No se dispone de datos de benchmarks de estos modelos comparables en la informacion proporcionada, salvo la comparativa de formato del propio autor entre el base MLX 4-bit y el checkpoint ajustado.

## Limitaciones y advertencias

- El modelo ofrece completion en el 100 % de los casos con informacion ausente (72 de 72), por lo que puede inventar fragmentos cuando falta contexto; el autor recomienda revisar cada edicion y ejecutar las pruebas habituales.
- Empeora en preguntas construidas que requieren evidencia del fichero circundante: de 84 a 76 aciertos sobre 144.
- Aumentan las autocomparaciones incorrectas en preguntas construidas con evidencia despues del cursor: de 0 a 7 sobre 1.099, segun la tabla de formato.
- Bajan los aciertos en condiciones que terminan en `null`: de 40 a 35 sobre 50 en la evaluacion del adaptador.
- El modelo esta especializado en Java y en el esquema FIM con tokens `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`; fuera de ese formato o de Java su comportamiento no esta documentado.
- Requiere preservar el espacio inicial en la completion y decodificar los token IDs juntos; decodificar de otra forma puede romper la indentacion del codigo generado.
- Licencia Apache 2.0 con terminos originales de Qwen; el modelo no relicencia el texto fuente de los extractos de entrenamiento (8.586 filas Apache-2.0, 303 BSD-2-Clause, 228 BSD-3-Clause y 10.883 MIT).
- Solo se publica formato MLX 4-bit; no hay versiones GGUF, vLLM ni CUDA en este repositorio.
- Las metricas publicadas son diagnosticas y no establecen tasas de error en produccion ni aceptacion de usuarios.
- El recuento de parametros del checkpoint no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir del recuento de la API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-4bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16
- Qwen2.5-Coder-7B Base (snapshot usado): https://huggingface.co/Qwen/Qwen2.5-Coder-7B/tree/0396a76181e127dfc13e5c5ec48a8cee09938b02
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Contacto para retirada de codigo fuente: models@openinline.dev
