# pearsonkyle/gemma4-e2b-translator-iq4-xs-gguf

## Resumen

`pearsonkyle/gemma4-e2b-translator-iq4-xs-gguf` es una cuantización experimental en formato GGUF del modelo `google/gemma-4-E2B-it`, publicada por el usuario pearsonkyle como artefacto de apoyo para una aplicación de aprendizaje de mandarín ("Free Live Translator"). No se ha aplicado ajuste fino adicional: se parte del modelo base de Google y de la cuantización intermedia de unsloth, y se generan pesos IQ4_XS calibrados con un mezcla bilingüe inglés-chino (corpus LLMTK y OPUS-100) mediante la herramienta Quant-Tuner.

El interés de esta ficha no está en una mejora de capacidades respecto al modelo original, sino en su empaquetado: un decodificador de aproximadamente 2,6 GB más un proyector multimodal (`mmproj`) de 357 MB que habilita entrada de imagen y audio en llama.cpp, con soporte declarado de tool calling y MCP para la aplicación anfitriona. El modelo base es multimodal y multilingüe (inglés y chino), con licencia Apache 2.0, lo que facilita su redistribución y uso comercial.

Es relevante ahora porque demuestra un flujo de cuantización de bajo nivel (imatrix, mezcla de precisión para tensores de audio) orientado a inferencia local en navegador o portátil, con validación empírica limitada pero documentada de forma transparente por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + proyector de visión/audio); detalles internos del base no disponibles |
| Parametros totales | 4.647.450.147 (según metadatos del Hub; el nombre "E2B" sugiere ~2B efectivos, discrepancia no aclarada en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de lanzamiento usa `-c 8192` |
| Tipos de cuantizacion | IQ4_XS (decodificador y visión del proyector) + Q5_K en tensores de audio elegibles (proyector mixto "IQ4_XS-A5") |
| Idiomas soportados | inglés (`en`) y chino (`zh`), según metadatos y casos de evaluación (incluye cantonés en las pruebas sintéticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo separado `mmproj` para multimodal |

Tamaños de archivo declarados:

| Archivo | Tamaño |
|---|---:|
| `Gemma-4-E2B-it-IQ4_XS.gguf` | 2624,1 MB |
| `mmproj-Gemma-4-E2B-it-IQ4_XS-A5.gguf` | 356,8 MB |
| Repo completo | 10,9 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base (`google/gemma-4-E2B-it`): no se indica número de capas, dimensión oculta, tipo de atención ni si emplea mecanismos como atención lineal o decodificación especulativa. Lo que sí se documenta es el proceso de cuantización: se parte de `unsloth/gemma-4-E2B-it-GGUF`, sin ajuste fino posterior, y se aplica cuantización IQ4_XS con matriz de importancia (imatrix) calibrada sobre una mezcla bilingüe de los corpus `pearsonkyle/llmtk-sft-corpus-v2` y `OPUS-100`.

La innovación técnica principal es el proyector multimodal mixto: en lugar de cuantizar todos los tensores del `mmproj` a IQ4_XS (986 MB en F16 frente a 357 MB en el proyector mixto), se usan Q5_K para los tensores de audio elegibles. El autor reporta que el proyector todo-IQ4_XS solo reprodujo 4/18 transcripciones exactas frente a 6/18 del proyector mixto, que además replicó todos los errores del F16. No se documenta RLHF, DPO ni datos de entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino (incluye cantonés en los casos de evaluación sintéticos).
- Entrada multimodal: imágenes y audio, mediante el archivo `mmproj` cargado con `--mmproj` en llama.cpp.
- Tool calling y function calling, con contrato MCP documentado en `eval/contract.json` (23/24 casos superados en pruebas sintéticas).
- Selección de herramientas y conversación abierta multi-turno para la aplicación anfitriona.
- Modo "thinking" desactivable (las pruebas se ejecutaron con thinking off y límite de 160 tokens de respuesta).
- Compatibilidad con endpoints OpenAI (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de razonamiento matemático avanzado, generación de código ni agentes autónomos multi-paso más allá del uso de herramientas.

## Casos de uso

- Práctica de mandarín conversacional local: la aplicación "Free Live Translator" usa el modelo para mantener turnos cortos en mandarín con ayuda léxica y traducción al inglés, aprovechando la cuantización de ~3 GB para ejecutarse en el navegador o en un portátil sin GPU dedicada.
- Traducción y transcripción de material didáctico: combinando el decodificador con el `mmproj` se pueden procesar capturas de lecciones o grabaciones de audio para extraer palabras clave en mandarín, como valida el autor en sus pruebas de imagen (6/6) y audio (5/6).
- Asistente con tool calling vía MCP: el contrato MCP de la app anfitriona permite que el modelo seleccione acciones (reproducir audio, mostrar traducción, abrir lección) en un flujo de conversación, con 23/24 aciertos en pruebas sintéticas.
- Despliegue offline en entornos sin conectividad: al ser GGUF con IQ4_XS, se puede servir con `llama-server` en local (`http://127.0.0.1:8080/v1`) y consumir desde cualquier cliente compatible con la API de OpenAI.
- Prototipado de aplicaciones bilingües inglés-chino: el modelo sirve como base para experimentos de chat y traducción en un rango de memoria muy reducido, útil para validar ideas antes de escalar a modelos mayores.
- Evaluación de técnicas de cuantización mixta: el repositorio incluye scripts y resultados (`eval/media-F16.json`, `eval/lines-F16.json`, etc.) que permiten reproducir la comparación entre proyector F16, IQ4_XS puro y mixto, útil para investigadores que estudian el impacto de la cuantización en tareas multimodales.
- Chat multimodal ligero en el navegador: la aplicación ofrece la opción "In this browser" con descarga del modelo IQ4_XS, adecuada para demos educativas donde no se quiere depender de servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica evaluaciones internas limitadas:

| Prueba | Original F16 | IQ4_XS-A5 (mixto) | IQ4_XS puro |
|---|---:|---:|---:|
| Acciones MCP correctas (24 casos sintéticos) | no disponible | 23/24 | no disponible |
| Palabras clave en imágenes (6 casos) | 6/6 | 6/6 | no disponible |
| Palabras clave en grabaciones de mandarín (6 casos) | 5/6 | 5/6 | no disponible |
| Líneas completas coincidentes (18 grabaciones) | 6/18 | 6/18 | 4/18 |

El propio autor advierte que la muestra es demasiado pequeña para establecer una ventaja general de calidad y que las pruebas sintéticas no ejecutaron acciones reales ni usaron datos de estudiantes.

## Requisitos de hardware

- VRAM estimada para inferencia: el decodificador IQ4_XS ocupa 2,62 GB y el proyector 357 MB; en la práctica se necesita aproximadamente 3-4 GB de memoria total (pesos más KV cache y buffers de trabajo), y el autor señala que la memoria de trabajo del navegador puede superar los 4 GB.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 8 GB o superiores, y en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4-6 GB de VRAM libre, y también en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj` y `--jinja`, `-c 8192`, `-np 1`), clientes compatibles con la API de OpenAI apuntando a `http://127.0.0.1:8080/v1`, y ejecución en navegador mediante la app del autor. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; las pruebas se hicieron con temperatura 0, thinking off y límite de 160 tokens por respuesta, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `pearsonkyle/gemma4-e2b-translator-iq4-xs-gguf` | 4.647.450.147 (metadatos) | no disponible (ejemplo con 8192) | GGUF IQ4_XS + mmproj mixto | Apache 2.0 | Cuantización experimental con imatrix bilingüe y proyector multimodal |
| `google/gemma-4-E2B-it` | no disponible | no disponible | safetensors (base) | Apache 2.0 | Modelo original de Google; sin cuantizar |
| `unsloth/gemma-4-E2B-it-GGUF` | no disponible | no disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Cuantizaciones estándar de unsloth; fuente de este trabajo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada, salvo las pruebas internas del proyector recogidas en la sección de benchmarks.

## Limitaciones y advertencias

- La cuantización IQ4_XS introduce errores observados: el autor documenta sustituciones de caracteres (幾 en lugar de 几) y confusiones léxicas (我教数学 frente a 我教授学) incluso en el proyector mixto que replica el F16.
- Las pruebas de calidad son sintéticas y de muestra pequeña (6 imágenes, 6 grabaciones, 18 líneas); no permiten concluir superioridad general.
- El modelo solo declara soporte de inglés y chino; el rendimiento en otros idiomas no está evaluado.
- La longitud de contexto efectiva no está documentada; el ejemplo usa 8192 tokens, pero no se confirma el máximo del modelo base.
- Riesgo de alucinación no cuantificado; el autor recomienda verificar el material de aprendizaje contra un diccionario.
- El uso de la memoria del navegador puede superar 4 GB, lo que puede provocar fallos en dispositivos con poca RAM.
- La reproducción de voz y el reconocimiento de micrófono en la app usan modelos separados; este GGUF no cubre esas funciones.
- Aunque la licencia es Apache 2.0, el modelo base es de Google y conviene revisar los términos del modelo original antes de un despliegue comercial.
- Discrepancia entre el nombre "E2B" y los 4,65 mil millones de parámetros reportados en los metadatos del Hub; no se aclara en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pearsonkyle/gemma4-e2b-translator-iq4-xs-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Cuantización intermedia de unsloth: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Aplicación Free Live Translator: https://pearsonkyle.github.io/learn-chinese-for-free/me/ai
- Chat con Mo: https://pearsonkyle.github.io/learn-chinese-for-free/talk/free
- Hugging Face Space: https://huggingface.co/spaces/pearsonkyle/Learn-Chinese-For-Free
- Código fuente de la app: https://github.com/pearsonkyle/learn-chinese-for-free
- Herramienta Quant-Tuner: https://github.com/pearsonkyle/Quant-Tuner
- Corpus de calibración LLMTK: https://huggingface.co/datasets/pearsonkyle/llmtk-sft-corpus-v2
- Corpus OPUS-100: https://huggingface.co/data (referencia incompleta en la model card)
