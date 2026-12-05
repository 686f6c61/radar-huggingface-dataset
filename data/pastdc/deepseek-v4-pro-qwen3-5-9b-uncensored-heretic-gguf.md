# pastdc/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF es una cuantizacion en formato GGUF del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, publicada por el usuario pastdc en Hugging Face. Se trata de una destilacion de razonamiento sobre una base Qwen3.5 de aproximadamente 9.200 millones de parametros, afinada con tecnicas de SFT, RL y GSPO, y posteriormente sometida a un proceso de "abliteration" o decensurado (etiquetado como heretic/uncensored) que elimina parte de los rechazos aprendidos durante el alineamiento. El resultado es un modelo orientado a generacion de texto, razonamiento matematico y cientifico, y uso de herramientas, con un enfasis explicito en reducir las negativas de seguridad.

El modelo se distribuye exclusivamente en formato GGUF, lo que lo hace apto para inferencia en CPU y GPU de consumo mediante llama.cpp, Ollama o LM Studio, y mantiene compatibilidad con transformers y text-generation-inference a traves de los metadatos del repositorio. Soporta seis idiomas declarados (ingles, chino, coreano, japones, espanol y ruso) y se publica bajo licencia Apache 2.0, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

Su relevancia actual radica en combinar un tamano manejable (9B) con capacidades de razonamiento destiladas de un modelo mayor (DeepSeek-V4-Pro), ademas de un conjunto de tecnicas de entrenamiento por refuerzo (GSPO, MTP) que buscan mejorar la calidad del razonamiento paso a paso. La variante "heretic" lo posiciona para casos donde el filtrado excesivo del modelo base resulta problematico, a costa de asumir riesgos de seguridad y sesgo que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5), con destilacion de razonamiento y MTP |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles de cuantizacion, no detallados en la informacion) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 85,1 GB con multiples ficheros); compatible con transformers y TGI |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen3.5 de ~9,2B parametros, una arquitectura transformer decoder-only. Sobre esa base se aplica una destilacion de razonamiento desde DeepSeek-V4-Pro, combinada con SFT (supervised fine-tuning) y entrenamiento por refuerzo. Los tags del repositorio mencionan explicitamente GSPO (Group Sequence Policy Optimization) y MTP (multi-token prediction), lo que sugiere un pipeline de RL con prediccion multi-token para acelerar y estabilizar el entrenamiento del razonamiento. Tambien aparecen etiquetas de "math" y "stem", indicando que el dataset de entrenamiento esta sesgado hacia matematicas y disciplinas cientificas.

El paso final es un proceso de "abliteration" o decensurado (etiquetado como heretic/uncensored/decensored), que tipicamente modifica los pesos para suprimir la direccion de activacion asociada a los rechazos de seguridad. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de abliteration. La publicacion por parte de pastdc es unicamente de cuantizaciones GGUF del modelo base de xtools-at, no un reentrenamiento adicional.

## Capacidades

- Generacion de texto conversacional multi-turno en seis idiomas (en, zh, ko, ja, es, ru).
- Razonamiento paso a paso con etiquetas think, heredado de la destilacion de DeepSeek-V4-Pro.
- Razonamiento matematico y de tipo STEM, reforzado por el entrenamiento en math/stem.
- Uso de herramientas y function calling / tool calling (tags tool-use y function-calling).
- Capacidades de agente y razonamiento multi-paso.
- Comportamiento "decensurado": menor tasa de rechazos ante peticiones que el modelo base rechazaria.
- Compatible con endpoints y text-generation-inference segun los metadatos del repo.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de algebra, calculo o demostraciones paso a paso gracias a la destilacion de razonamiento y al entrenamiento especifico en math/stem, util para tutoria o generacion de soluciones explicadas.
- Generacion de codigo y scripts: con soporte de tool calling, puede integrarse en asistentes de IDE o pipelines que requieran invocar funciones y APIs externas.
- Agentes automatizados multi-paso: su capacidad de razonamiento encadenado y function calling lo hace apto para orquestar tareas que requieren varias llamadas a herramientas.
- Atencion al cliente multilingue: los seis idiomas declarados permiten desplegar un asistente conversacional en ingles, chino, coreano, japones, espanol y ruso, con la salvedad de que la calidad por idioma no esta documentada.
- Investigacion sobre alineamiento y seguridad: la variante "heretic" es util para estudiar el comportamiento de modelos decensurados y comparar tasas de rechazo frente al modelo base.
- Despliegue local en hardware de consumo: al estar en GGUF, puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo sin GPU de datacenter, para prototipado y pruebas offline.
- Generacion de contenido creativo sin filtros restrictivos: para casos donde el modelo base resulta demasiado conservador, con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para ~9,2B parametros, en cuantizacion Q4_K_M se requiere aproximadamente 6-7 GB de VRAM; en Q8_0 alrededor de 10-11 GB; en FP16 unos 18-19 GB. Estas cifras son estimaciones estandar por tamano, no datos oficiales del repo.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4/Q5; RTX 4090 (24 GB) para Q8 o FP16; A100/H100 para despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (formato GGUF); vLLM y TGI requieren conversion a safetensors o soporte del formato, no confirmado en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (este, GGUF) | ~9,2B | no disponible | Apache 2.0 | Gated en HF | Decensurado, GGUF, 6 idiomas |
| Qwen3.5-9B (base) | ~9B | no disponible | segun Qwen | publico | Modelo base alineado, sin decensurar |
| DeepSeek-R1-Distill-Qwen-7B | ~7B | no disponible | MIT/Apache segun variante | publico | Destilacion de razonamiento comparable en tamano |

La comparativa se limita a categorias por tamano y tarea; no hay datos de rendimiento publicados para este modelo que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo decensurado ("heretic"): la supresion de rechazos aumenta el riesgo de generar contenido danino, ofensivo o inseguro; no apto para produccion sin filtros adicionales.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en razonamiento largo y datos factuales.
- No se documenta la longitud de contexto; asumir limites conservadores hasta verificarlo.
- La calidad multilingue en espanol, ruso, coreano y japones no esta validada con benchmarks.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; el uso comercial esta permitido por Apache 2.0 pero la responsabilidad sobre el contenido generado recae en el desplegador.
- El repositorio tiene muy poca traccion (1 descarga, 0 likes) y fue creado en 2026-11-17; no hay validacion comunitaria ni garantias de mantenimiento.
- Las cuantizaciones GGUF pueden degradar la calidad del razonamiento en niveles bajos (Q2/Q3).
- No se dispone de informacion sobre sesgos especificos ni sobre el proceso exacto de abliteration aplicado.

## Enlaces

- Hugging Face: https://huggingface.co/pastdc/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
