# ZakoMTF/CialloLM-1M-GGUF

## Resumen

CialloLM-1M-GGUF es un modelo de lenguaje de un millón de parámetros publicado por ZakoMTF en Hugging Face bajo licencia MIT. No es un modelo conversacional general: su comportamiento esperado es devolver siempre una única cadena fija, `Ciallo～(∠・ω< )⌒★`, independientemente de la entrada. El repositorio incluye, además de los pesos en formato GGUF, un archivo de gramática GBNF que restringe la generación en tiempo de inferencia para forzar exactamente esa respuesta.

El interés técnico del artefacto no reside en sus capacidades lingüísticas, sino en su uso como demostración mínima de generación restringida por gramática (grammar-constrained generation) con llama.cpp. El modelo card advierte explícitamente de que el archivo GBNF no se aplica de forma automática por estar en el mismo directorio que el GGUF: el motor de inferencia debe cargarlo de forma explícita mediante el parámetro `--grammar-file`.

Con un tamaño de repositorio de 0,0 GB y pesos F32, el modelo está pensado para pruebas de integración, validación de pipelines de gramáticas y ejemplos docentes de despliegue con llama.cpp, no para responder preguntas, generar código ni ejecutar instrucciones. Su único idioma declarado es el inglés, aunque la respuesta fija contiene caracteres de ancho completo y símbolos no ASCII.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.000.000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32 (única variante publicada) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF, acompañado de archivo de gramática GBNF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (transformer, tipo de atención, número de capas ni dimensión de los embeddings). El dato objetivo es el recuento de parámetros, 1.000.000, y el formato de publicación en GGUF con precisión F32, lo que sugiere un modelo deliberadamente diminuto orientado a demostración y no a producción.

Tampoco se documentan el corpus de entrenamiento, el número de tokens procesados ni si hubo ajuste por instrucciones, RLHF o DPO. El comportamiento descrito en la model card (respuesta fija ante cualquier entrada) es coherente con un modelo sobreajustado a una única secuencia objetivo, pero el autor no publica detalles del proceso. La innovación destacable del artefacto es el uso combinado de pesos GGUF y gramática GBNF para garantizar la salida exacta en inferencia.

## Capacidades

- Generación de una cadena fija y determinista: `Ciallo～(∠・ω< )⌒★`.
- Generación restringida por gramática GBNF, que limita el espacio de tokens válidos durante la decodificación.
- Compatibilidad con llama.cpp y su parámetro `--grammar-file`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No ofrece capacidades multilingües reales; el único idioma declarado es el inglés.
- No incluye visión, audio, modo de razonamiento ni etiquetas think.
- No está diseñado para preguntas factuales, código ni matemáticas.

## Casos de uso

- Prueba de integración de llama.cpp: verificar que la versión instalada reconoce `--grammar-file` y `--n-predict` ejecutando el modelo con el GBNF incluido y comprobando que la salida coincide carácter a carácter con la cadena objetivo.
- Validación de pipelines de gramáticas en CI: usar el modelo como caso de prueba mínimo para asegurar que el sistema de build descarga, carga y aplica correctamente archivos GBNF antes de desplegar modelos mayores.
- Docencia sobre decodificación restringida: ejemplificar en un taller cómo una gramática reduce el espacio de tokens válidos y cómo `--temp 0` combinado con GBNF produce salidas reproducibles.
- Prueba de compatibilidad de motores de inferencia: comprobar si una herramienta concreta (llama.cpp CLI, wrappers propios) expone parámetros de gramática, ya que Ollama y otros encapsulados no cargan el GBNF automáticamente.
- Demostración de empaquetado GGUF: servir como referencia de estructura de repositorio con pesos y gramática separados, útil para documentar convenciones de publicación.
- Test de regresión de caracteres no ASCII: validar que el pipeline conserva correctamente el tilde de ancho completo `～`, paréntesis y símbolos especiales sin normalización ni pérdida de bytes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F32, dado el millón de parámetros; el cuello de botella es el propio runtime de llama.cpp, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en CPU.
- Cabe en cualquier GPU consumer y también en ejecución exclusiva por CPU.
- Opciones de despliegue: llama.cpp (CLI con `--grammar-file`), así como otros motores compatibles con GGUF que expongan parámetros de gramática. Ollama no aplica el GBNF automáticamente.
- Latencia y throughput: no disponibles de forma publicada; por el tamaño, la latencia vendrá dominada por el arranque del proceso y la carga del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Formato |
|---|---|---|---|---|---|
| CialloLM-1M-GGUF | 1.000.000 | no disponible | Salida fija con GBNF | MIT | GGUF + GBNF |
| Modelos conversacionales pequeños (p. ej. variantes de ~1B) | ~1.000.000.000 | variable | Chat general | variable | safetensors, GGUF |
| Gramáticas GBNF en llama.cpp (sin modelo asociado) | no aplica | no aplica | Restricción de decodificación | MIT (llama.cpp) | GBNF |

No se dispone de alternativas directamente comparables en la misma categoría (modelos de salida fija con gramática publicada); la comparación con modelos conversacionales pequeños es solo orientativa por orden de magnitud de parámetros.

## Limitaciones y advertencias

- No es un modelo de chat: no responde preguntas, no ejecuta instrucciones ni genera código.
- Sin el archivo GBNF cargado explícitamente, la salida puede desviarse de la cadena objetivo según pesos, prompt y parámetros de generación.
- El GBNF no se activa por estar en el mismo repositorio o directorio; requiere `--grammar-file` en el motor.
- Encapsulados como Ollama no cargan el GBNF automáticamente; hay que verificar la interfaz de gramática del motor.
- La cadena objetivo es sensible a caracteres: tilde de ancho completo `～`, espacios, paréntesis y símbolos deben coincidir exactamente.
- Riesgo de alucinación irrelevante por diseño, pero el modelo no aporta conocimiento factual verificable.
- Idioma declarado únicamente inglés; la respuesta fija contiene caracteres no ASCII que pueden sufrir problemas de codificación en pipelines mal configurados.
- Licencia MIT: permite uso comercial, copia, modificación y distribución conservando el aviso de copyright y licencia.
- No apto para producción como componente de atención al cliente, RAG ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/ZakoMTF/CialloLM-1M-GGUF
- Documentación de la CLI de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/tools/cli/README.md
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
