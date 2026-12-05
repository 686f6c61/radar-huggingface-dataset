# pranil00/ONIX-codegemma-7b-it-GGUF

## Resumen

ONIX-codegemma-7b-it-GGUF es una cuantización en formato GGUF del modelo CodeGemma 7B Instruct, publicada por el usuario pranil00 bajo la etiqueta de comunidad "ONIX". El modelo base es la versión afinada para instrucciones de CodeGemma 7B, distribuida por Unsloth (unsloth/codegemma-7b-it), que a su vez deriva del CodeGemma de Google. Se trata, por tanto, de una conversión de pesos a Q4_K_M realizada con llama.cpp sobre Apple Silicon (Metal), pensada para ejecución local en hardware de consumo.

El modelo conserva la naturaleza de CodeGemma: un transformer decoder-only especializado en generación y comprensión de código, con 8.537.680.896 parámetros totales según los safetensors del modelo base (aproximadamente 8,5 mil millones). Al estar cuantizado a Q4_K_M, el peso del fichero GGUF se reduce a unos 4,96 GB, lo que lo hace desplegable en GPUs de consumo con 8 GB o más de VRAM y en equipos Apple Silicon mediante Ollama o llama.cpp.

La relevancia de esta ficha es práctica: ofrece una vía sencilla para ejecutar CodeGemma 7B Instruct en local sin necesidad de infraestructura de servidor, manteniendo la licencia Apache 2.0 del modelo original. No obstante, se trata de una publicación de terceros con escasa documentación técnica y sin benchmarks propios, por lo que debe evaluarse como una conversión de pesos más que como un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Gemma), segun modelo base CodeGemma 7B |
| Parametros totales | 8.537.680.896 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base CodeGemma 7B soporta 8.192 tokens) |
| Tipos de cuantizacion | Q4_K_M (unico publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano del fichero Q4_K_M: 4,96 GB; repo: 5,3 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es CodeGemma 7B Instruct, un transformer decoder-only de la familia Gemma de Google, especializado en tareas de código mediante preentrenamiento adicional sobre datos de programación y un ajuste fino supervisado para seguir instrucciones. La versión aquí distribuida pasa por Unsloth (unsloth/codegemma-7b-it) antes de ser cuantizada. No se dispone en la informacion proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación técnica de esta publicación concreta es la conversión a GGUF Q4_K_M realizada con llama.cpp sobre Apple Silicon Metal, que el autor declara verificada como conversión auténtica de tensores. La cuantización Q4_K_M aplica 4 bits con mezcla de precisión (algunas capas en mayor precisión) para equilibrar tamaño y calidad. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal en esta ficha.

## Capacidades

- Generación de texto y código: el modelo está orientado a completar, explicar y generar código en múltiples lenguajes de programación.
- Razonamiento sobre código: puede analizar fragmentos, detectar errores y proponer correcciones.
- Instrucciones conversacionales: la variante "it" está afinada para seguir instrucciones en formato conversacional.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingües: no disponible; el modelo base CodeGemma está orientado principalmente a inglés y código.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente de programación en local: ejecutable con Ollama o llama.cpp en un portátil o estación de trabajo, permite autocompletar y explicar código sin enviar datos a la nube, gracias a su tamaño de 4,96 GB en Q4_K_M.
- Revisión de código en preproducción: integrado en scripts de CI o en editores, puede señalar errores sintácticos y sugerir parches en lenguajes habituales (Python, JavaScript, C++), aprovechando su especialización en código.
- Generación de tests unitarios: dado un fragmento de código, el modelo puede proponer casos de prueba, útil en equipos que quieran automatizar parte de la cobertura sin depender de APIs externas.
- Documentación técnica asistida: generar docstrings y comentarios a partir de funciones, con la ventaja de poder ejecutarse en hardware de consumo y mantener el código fuente dentro de la organización.
- Prototipado educativo: entorno de aprendizaje para estudiantes que quieran experimentar con modelos de código en local usando Ollama, sin coste de API y con licencia Apache 2.0.
- Automatización de tareas de refactorización sencilla: renombrar variables, extraer funciones o convertir fragmentos entre lenguajes, en un pipeline por lotes ejecutado en una GPU de consumo.
- Chat técnico interno: desplegado como endpoint compatible con la API de OpenAI (el repo incluye la etiqueta endpoints_compatible), puede servir de asistente interno para dudas de programación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantización Q4_K_M (fichero de 4,96 GB más overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en el entorno profesional, A100 o H100 si se busca throughput alto, aunque el modelo es pequeño para estas GPUs.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060, RTX 4070) y en Apple Silicon con memoria unificada de 8 GB o más.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-codegemma-7b-it-GGUF`), llama.cpp (`llama-cli`), y en general cualquier runtime compatible con GGUF (llama-cpp-python, LM Studio, text-generation-webui). No se documenta soporte nativo en vLLM o TGI para este repo GGUF concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependerán del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-codegemma-7b-it-GGUF (este) | 8,54 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face, Ollama |
| CodeGemma 7B Instruct (Google, original) | ~8,5 B | 8.192 tokens (segun modelo base) | safetensors | Gemma Terms of Use | Hugging Face, Kaggle |
| CodeLlama 7B Instruct (Meta) | 7 B | 16.384 tokens | safetensors, GGUF | Llama 2 Community License | Hugging Face, Ollama |
| Qwen2.5-Coder 7B Instruct | 7,6 B | 32.768 tokens | safetensors, GGUF, AWQ | Apache 2.0 | Hugging Face, Ollama |

Nota: los datos de contexto y licencia de los modelos comparados corresponden a sus versiones oficiales; no se dispone de benchmarks comparativos en la informacion proporcionada para este repo concreto.

## Limitaciones y advertencias

- Publicación de terceros: el repo no está mantenido por Google ni por Unsloth; la calidad de la conversión GGUF depende del autor y no hay garantía de soporte a largo plazo.
- Sin benchmarks propios: no se han publicado evaluaciones de calidad tras la cuantización Q4_K_M, por lo que la degradación respecto al modelo original es desconocida.
- Sesgos conocidos: heredados del modelo base CodeGemma y de sus datos de entrenamiento; no documentados en esta ficha.
- Riesgo de alucinación: presente como en cualquier LLM; en código puede generar APIs o funciones inexistentes, por lo que requiere revisión humana.
- Limitaciones de contexto e idioma: el contexto no está documentado en este repo; el modelo base está orientado a inglés y código, con soporte limitado de otros idiomas.
- Restricciones de licencia: se declara Apache 2.0, lo que permite uso comercial, pero conviene verificar la cadena de licencias del modelo base (CodeGemma de Google se distribuye bajo Gemma Terms of Use, no Apache 2.0), ya que la relicencia a Apache 2.0 por parte de un tercero puede ser discutible.
- Caveat para producción: al ser una única cuantización Q4_K_M sin variantes Q5/Q8 ni safetensors en el repo, no hay margen para elegir precisión; para producción de alta calidad conviene usar el modelo base en safetensors o una cuantización de mayor precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-codegemma-7b-it-GGUF
- Modelo base en Hugging Face: https://huggingface.co/unsloth/codegemma-7b-it
- CodeGemma (Google) en Hugging Face: https://huggingface.co/google/codegemma-7b-it
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
