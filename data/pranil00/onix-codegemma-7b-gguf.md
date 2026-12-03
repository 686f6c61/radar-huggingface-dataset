# pranil00/ONIX-codegemma-7b-GGUF

## Resumen

ONIX-codegemma-7b-GGUF es una cuantización en formato GGUF (Q4_K_M) del modelo TechxGenus/CodeGemma-7b, publicada por el usuario pranil00 bajo la etiqueta "ONIX Community". No se trata de un modelo entrenado desde cero, sino de una conversión de pesos del CodeGemma-7b original de Google a un formato optimizado para inferencia local con llama.cpp y Ollama. El modelo base pertenece a la familia CodeGemma de Google, especializada en generación de código, y cuenta con 8.537.680.896 parámetros totales según los safetensors del repositorio.

La relevancia de esta publicación radica en que permite ejecutar un modelo de código de ~8.500 millones de parámetros en hardware de consumo gracias a la cuantización Q4_K_M, que reduce el peso de los ficheros a aproximadamente 4,96 GB. Sin embargo, se trata de una republicación no oficial: el autor no es Google ni el creador del modelo base, y la model card es extremadamente escueta, sin información sobre el proceso de cuantización más allá de una mención a "Apple Silicon Metal" y a una verificación con llama.cpp.

El contexto de la ficha es limitado: no hay información publicada sobre datos de entrenamiento, benchmarks propios, idiomas soportados ni detalles técnicos adicionales más allá de los metadatos del repositorio. Todo lo que se describe a continuación sobre arquitectura y capacidades se infiere del modelo base CodeGemma-7b, no de documentación específica de esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de CodeGemma-7b; no detallada en la model card) |
| Parametros totales | 8.537.680.896 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card de esta cuantización no documenta la arquitectura interna ni el proceso de entrenamiento. El modelo base, TechxGenus/CodeGemma-7b, deriva de la familia CodeGemma de Google, que emplea una arquitectura transformer decoder-only con 7.000 millones de parámetros nominales (8.537.680.896 reales contando embeddings y cabezas). CodeGemma se entrenó sobre una mezcla de datos de código y texto, con variantes especializadas en rellenado de código (fill-in-the-middle) y en instrucciones.

En cuanto al proceso de cuantización, la model card indica únicamente que los pesos se convirtieron con llama.cpp en hardware Apple Silicon (Metal) y que la conversión fue "verificada como auténtica". No se especifica la versión de llama.cpp, el método exacto de calibración para Q4_K_M, ni si se preservaron todas las capas del modelo original. No hay información sobre RLHF, DPO ni ajuste fino adicional en esta publicación.

## Capacidades

- Generación de texto y código: al heredar CodeGemma-7b, está orientado a completar y generar código en múltiples lenguajes de programación.
- Rellenado de código (fill-in-the-middle): capacidad típica de la familia CodeGemma, aunque no confirmada explícitamente en esta cuantización.
- Razonamiento sobre código: explicación, refactorización y depuración de fragmentos.
- Instrucciones en lenguaje natural: el modelo base TechxGenus/CodeGemma-7b es una variante ajustada para seguir instrucciones.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Autocompletado de código en el editor: el modelo puede integrarse en plugins de VS Code o Neovim mediante llama.cpp u Ollama para sugerir líneas y bloques mientras se escribe, aprovechando su especialización en código y su tamaño manejable en Q4_K_M.
- Asistente de refactorización local: un desarrollador puede ejecutar el modelo en su portátil para reescribir funciones, renombrar variables de forma coherente o extraer métodos, sin enviar código propietario a servicios en la nube.
- Generación de tests unitarios: dado un fragmento de código, el modelo puede proponer casos de prueba en el mismo lenguaje, útil en pipelines de CI/CD donde se quiera un primer borrador automático.
- Explicación de código heredado: para equipos que mantienen bases de código antiguas, el modelo puede resumir qué hace una función o un módulo y señalar posibles errores.
- Prototipado rápido en entornos con recursos limitados: al ocupar ~5 GB en disco y caber en GPUs de consumo, permite montar un servidor de inferencia local para demos o pruebas internas sin depender de APIs externas.
- Traducción entre lenguajes de programación: conversión de snippets de Python a JavaScript, de Java a Kotlin, etc., como apoyo en migraciones puntuales.
- Documentación automática de APIs: generación de docstrings y comentarios a partir de firmas de funciones, integrable en herramientas de generación de documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas de MMLU, HumanEval, GSM8K ni ninguna otra evaluación, ni para el modelo cuantizado ni para el modelo base. Tampoco se documentan latencias o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en Q4_K_M (el fichero GGUF pesa 4,96 GB; hay que sumar el contexto y overhead de llama.cpp).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en el ámbito profesional, A100 o H100 aunque sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM; en 6 GB puede funcionar con contexto reducido.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (el autor documenta `ollama run pranil00/ONIX-codegemma-7b-GGUF`), y cualquier runtime compatible con GGUF (koboldcpp, LM Studio, text-generation-webui).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ONIX-codegemma-7b-GGUF (esta ficha) | 8.537.680.896 | No disponible | Apache 2.0 | GGUF Q4_K_M | Cuantización no oficial de CodeGemma-7b |
| TechxGenus/CodeGemma-7b (base) | ~8.500 M | No disponible | Apache 2.0 (heredada de Gemma) | safetensors | Modelo original sin cuantizar |
| Google CodeGemma-7b (oficial) | ~8.500 M | No disponible | Gemma Terms of Use | safetensors | Publicación oficial de Google |
| Otros GGUF de CodeGemma en el Hub | ~8.500 M | Variable | Apache 2.0 / Gemma | GGUF | Múltiples cuantizaciones comunitarias (Q4_0, Q5_K_M, Q8_0, etc.) |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks que permitan una comparación de rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- Publicación no oficial: el autor (pranil00) no es Google ni el creador del modelo base; no hay garantía de que la cuantización preserve fielmente el comportamiento del original.
- Model card mínima: no se documentan datos de entrenamiento, idiomas, contexto ni evaluaciones, lo que dificulta validar el modelo para producción.
- Riesgo de alucinación: inherente a los modelos de lenguaje; en código puede generar APIs inexistentes o funciones con firmas incorrectas.
- Sesgos: no documentados; al derivar de CodeGemma, puede heredar sesgos del corpus de entrenamiento original (predominio de ciertos lenguajes y estilos de código).
- Limitaciones de contexto e idioma: no disponibles; no se puede confirmar la ventana de contexto efectiva ni el soporte multilingüe.
- Restricciones de licencia: la model card declara Apache 2.0, pero el modelo base CodeGemma de Google se distribuye bajo Gemma Terms of Use, que imponen restricciones de uso comercial y de redistribución. Conviene verificar la compatibilidad antes de un uso comercial, ya que la licencia declarada en esta cuantización puede no reflejar los términos del modelo original.
- Caveat para producción: al ser una cuantización Q4_K_M, hay pérdida de precisión respecto al modelo en fp16; para tareas críticas se recomienda validar contra el modelo base o usar cuantizaciones superiores (Q6_K, Q8_0).
- Fecha de creación anómala: el repositorio figura creado en 2026-11-29, lo que podría indicar un error en los metadatos; conviene contrastar la procedencia antes de confiar en él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-codegemma-7b-GGUF
- Modelo base: https://huggingface.co/TechxGenus/CodeGemma-7b
- Familia CodeGemma de Google (referencia): https://huggingface.co/google/codegemma-7b
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
