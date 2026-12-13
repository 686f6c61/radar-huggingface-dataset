# Szakalakel/Qwen3-Coder-30B-A3B-Instruct

## Resumen

Qwen3-Coder-30B-A3B-Instruct es un modelo de lenguaje causal especializado en generación de código y flujos de trabajo agénticos, desarrollado por el equipo Qwen de Alibaba. Se trata de la variante compacta de la familia Qwen3-Coder, con 30.500 millones de parámetros totales y 3.300 millones activos gracias a una arquitectura Mixture-of-Experts (MoE) con 128 expertos y 8 activados por token. El repositorio analizado es un espejo publicado por el usuario Szakalakel bajo licencia Apache 2.0.

El modelo está diseñado para tareas de codificación agéntica, uso de navegador y comprensión de repositorios a gran escala, con una ventana de contexto nativa de 262.144 tokens ampliable hasta 1 millón mediante Yarn. Incorpora un formato de function calling específico optimizado para plataformas como Qwen Code y CLINE, lo que lo posiciona como una alternativa eficiente en coste de inferencia frente a modelos densos de tamaño comparable.

Su relevancia actual radica en la combinación de rendimiento cercano a modelos mucho mayores con un coste de activación muy reducido (3,3B parámetros por token), lo que permite desplegarlo en hardware más modesto manteniendo capacidades de contexto largo y razonamiento agéntico sobre bases de código extensas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Experts (qwen3_moe) |
| Parámetros totales | 30.532.122.624 (30,5B) |
| Parámetros activos | 3,3B |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con Yarn |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; soporte de GGUF vía llama.cpp/Ollama según la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); conversión a GGUF disponible en herramientas de terceros |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer causal con capas MoE: 48 capas, 128 expertos por capa con 8 activados por token, y atención con Grouped-Query Attention (GQA) de 32 cabezas para consultas y 4 para claves/valores. Esta configuración reduce drásticamente el coste computacional por token en inferencia (3,3B parámetros activos) manteniendo una capacidad de representación equivalente a un modelo denso de 30B. El entrenamiento combina fases de preentrenamiento y postentrenamiento, aunque la model card no detalla el volumen de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Una innovación destacable es su especialización en codificación agéntica: el modelo incorpora un formato de function calling diseñado específicamente para integración con herramientas como Qwen Code y CLINE, y soporta únicamente modo no-thinking (no genera bloques con etiquetas think). El contexto extendido mediante Yarn permite el análisis de repositorios completos, un caso de uso para el que la model card indica optimización explícita.

## Capacidades

- Generación de código en múltiples lenguajes y resolución de problemas de programación.
- Codificación agéntica: uso de herramientas y function calling con formato dedicado, compatible con OpenAI API.
- Uso de navegador agéntico (agentic browser-use) según los highlights del autor.
- Comprensión de repositorios a escala gracias a la ventana de 262K tokens (1M con Yarn).
- Razonamiento multi-paso orientado a tareas de ingeniería de software.
- Integración con plataformas de desarrollo como Qwen Code y CLINE.
- Modo no-thinking exclusivamente: no genera bloques de razonamiento con etiquetas think, y no requiere el parámetro `enable_thinking=False`.
- Capacidades multilingües: no disponible (la model card no especifica idiomas).

## Casos de uso

- Asistente de codificación en IDE: integrado mediante function calling en editores como CLINE, el modelo puede leer archivos, proponer parches y ejecutar herramientas del entorno de desarrollo, aprovechando su formato de tool calling nativo.
- Revisión de repositorios completos: con 262K tokens de contexto, puede analizar bases de código extensas en una sola pasada para detectar inconsistencias, dependencias obsoletas o vulnerabilidades, sin necesidad de fragmentar el código.
- Automatización de pipelines CI/CD: el modelo puede generar y validar parches automáticamente, invocando herramientas de test y linting mediante function calling dentro de un flujo agéntico.
- Agente de navegación web para documentación técnica: su soporte de agentic browser-use permite construir agentes que consulten documentación, foros o APIs y sinteticen respuestas con código funcional.
- Generación de tests unitarios: dado un módulo o función, el modelo produce suites de pruebas con cobertura de casos límite, adecuado por su especialización en tareas de ingeniería de software.
- Migración de código entre lenguajes o frameworks: el contexto largo permite cargar el código fuente completo y las guías de destino en una única ventana, generando traducciones coherentes a nivel de proyecto.
- Despliegue local en estaciones de trabajo: al activar solo 3,3B parámetros, es viable ejecutarlo con cuantización en GPUs de consumo mediante llama.cpp u Ollama, según indica la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un rendimiento significativo en codificación agéntica y uso de navegador, pero remite al blog y al informe técnico de Qwen3 para las cifras concretas, que no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 61 GB solo para pesos (el repositorio ocupa 61,1 GB), por lo que requiere GPUs de 80 GB (A100, H100) o múltiples GPUs.
- Cuantización a 8 bits: en torno a 30-32 GB de VRAM; viable en una RTX 5090 (32 GB) o A100 40 GB.
- Cuantización a 4 bits (GGUF Q4): aproximadamente 17-19 GB de VRAM; cabe en RTX 4090 (24 GB), RTX 4080 Super (16 GB con contexto reducido) y similares.
- GPU recomendadas: A100 80 GB o H100 para contexto completo en precisión nativa; RTX 4090/5090 para cuantizaciones de 4-8 bits con contexto reducido.
- La model card advierte de posibles errores OOM y sugiere reducir el contexto a 32.768 tokens si ocurren.
- Opciones de despliegue: transformers (requiere versión >= 4.51.0 para evitar el error `KeyError: 'qwen3_moe'`), vLLM con endpoint compatible con OpenAI, llama.cpp, Ollama, LMStudio, MLX-LM y KTransformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct | 30,5B | 3,3B | 262K (1M con Yarn) | Apache 2.0 | MoE especializado en código agéntico |
| Qwen3-Coder-480B-A35B-Instruct | 480B | 35B | 262K (1M con Yarn) | Apache 2.0 | Variante mayor de la misma familia; mayor coste de inferencia |
| Alternativas densas de ~30B | ~30B | 30B | variable | variable | Mayor coste por token al no usar MoE |

La comparación con modelos de otras familias no está disponible en la información proporcionada. Frente a la variante de 480B de la misma familia, este modelo reduce el coste de activación en más de diez veces (3,3B frente a 35B) a cambio de menor capacidad absoluta.

## Limitaciones y advertencias

- Solo soporta modo no-thinking: no genera cadenas de razonamiento explícitas con etiquetas think, lo que puede limitar tareas que se beneficien de razonamiento extendido.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en APIs o funciones poco documentadas; conviene validar el código generado en producción.
- La model card no especifica los idiomas soportados ni los sesgos conocidos; se desconoce el comportamiento en castellano y otras lenguas distintas del inglés.
- El contexto completo de 262K tokens exige hardware de gama alta; en configuraciones reducidas hay que limitar la ventana y pueden aparecer errores OOM.
- Este repositorio concreto es un espejo de terceros (Szakalakel) con 0 descargas y 0 likes; para producción se recomienda usar el repositorio oficial de Qwen, ya que el espejo podría no estar actualizado.
- Requiere transformers >= 4.51.0; versiones anteriores fallan al cargar la arquitectura qwen3_moe.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el enlace de licencia oficial del repositorio de Qwen para confirmar términos.
- El tamaño del repositorio (61,1 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Szakalakel/Qwen3-Coder-30B-A3B-Instruct
- Repositorio oficial: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Licencia oficial: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct/blob/main/LICENSE
- Blog de Qwen3-Coder: https://qwenlm.github.io/blog/qwen3-coder/
- GitHub de Qwen3-Coder: https://github.com/QwenLM/Qwen3-Coder
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Informe técnico Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Chat de Qwen: https://chat.qwen.ai/
