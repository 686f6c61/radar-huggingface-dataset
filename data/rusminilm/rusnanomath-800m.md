# RusMiniLM/RusNanoMath-800M

## Resumen

RusNanoMath-800M es un modelo open-weights de razonamiento matemático bilingüe (ruso e inglés) desarrollado por RusMiniLM, disponible en Hugging Face. Con unos 853 millones de parámetros, se construye sobre la arquitectura híbrida de Qwen3.5 con capas de atención lineal (Gated Delta Rule), y se alinea mediante SFT multietapa sobre cadenas de razonamiento (CoT) seguido de SimPO (Simple Preference Optimization). Su objetivo es ofrecer razonamiento matemático competitivo en un tamaño "nano" (sub-1B), capaz de ejecutarse en hardware de consumo.

Su relevancia radica en que, pese a su tamaño, supera a modelos de 1.5B–3B en benchmarks de matemáticas de competición: alcanza un 36,2 % en MATH-500 y un 52,4 % en la subsección de Álgebra de MATH-500, acercándose a Llama-3.1-8B (53,8 %) en esa categoría. Además, la arquitectura de atención lineal híbrida ofrece complejidad de memoria de estado O(1) durante la generación, lo que reduce el coste de inferencia con contextos largos.

Es especialmente útil para desarrolladores que necesitan un modelo matemático ligero, con licencia Apache 2.0, soporte de GGUF en precisión completa y ventana de contexto de hasta 32 768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5 con atención lineal (Gated Delta Rule) |
| Parametros totales | 852.985.920 (~800M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | F16 (GGUF sin pérdida); no se documentan otras cuantizaciones |
| Idiomas soportados | Ruso, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (F16) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3.5 con atención híbrida lineal mediante capas Gated Delta Rule. Esta combinación permite mantener una complejidad de memoria de estado O(1) durante la generación, en contraste con la complejidad cuadrática de la atención estándar, lo que hace la inferencia más eficiente con contextos largos sin sacrificar parte de la calidad del razonamiento.

El entrenamiento consta de varias etapas: primero un SFT (supervised fine-tuning) específico sobre cadenas de razonamiento (CoT) orientadas a matemáticas de competición y olimpiadas, y después un alineamiento de preferencias mediante SimPO (Simple Preference Optimization). No se ha publicado información sobre el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Razonamiento matemático multi-paso (CoT) en problemas de aritmética, álgebra y competición (olimpiadas).
- Resolución de problemas simbólicos de álgebra, con respuestas en formato `\boxed{}` según los ejemplos de la model card.
- Generación de texto conversacional en ruso e inglés.
- Aritmética de nivel escolar con cadenas de razonamiento multi-paso (GSM8K).
- Inferencia determinista (decodificación greedy, `do_sample=False`, temperatura 0) recomendada por el autor para máxima fiabilidad.
- Etiquetas think: la model card menciona CoT pero no documenta explícitamente un modo de pensamiento con etiquetas think.
- No se documenta tool calling, function calling, ni capacidades de visión o audio.

## Casos de uso

- **Tutores de matemáticas en ruso e inglés**: dado su rendimiento en GSM8K (52 %) y MATH-500 (36,2 %), puede integrarse en aplicaciones educativas que expliquen soluciones paso a paso de problemas de álgebra y aritmética escolar.
- **Asistentes de álgebra simbólica en hardware modesto**: con ~1,6 GB de VRAM en BF16, es adecuado para resolver ecuaciones polinómicas y problemas de competición de álgebra en portátiles sin GPU dedicada de gama alta.
- **Filtrado y pre-selección de problemas de olimpiadas**: puede usarse como evaluador inicial en pipelines de generación de problemas matemáticos, descartando soluciones incorrectas antes de pasarlas a modelos mayores.
- **Despliegue local con Ollama o llama.cpp**: el GGUF F16 incluido en el repo permite ejecutarlo offline en estaciones de trabajo sin conexión, útil para entornos con restricciones de privacidad (datos de estudiantes, por ejemplo).
- **Generación de datos sintéticos matemáticos**: puede actuar como generador económico en pipelines de destilación, produciendo cadenas CoT que luego se filtran para entrenar o ajustar modelos más grandes.
- **Agentes ligeros de verificación aritmética**: su baja huella de memoria y su ventana de 32.768 tokens permiten integrarlo como verificador de cálculos en flujos de trabajo más amplios sin penalizar el coste de los modelos principales.
- **Investigación en atención lineal**: al ser una implementación abierta de la arquitectura híbrida Gated Delta Rule de Qwen3.5 en tamaño reducido, sirve como base experimental para estudios de eficiencia de atención.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | RusNanoMath-800M | Llama-3.1-8B | Qwen2.5-1.5B | Llama-3.2-3B | Gemma-2-2B | SmolLM2-1.7B | Llama-3.2-1B | Mistral-7B-Instruct |
|---|---|---|---|---|---|---|---|---|
| MATH-500 (global) | 36,2 % | no disponible | no disponible | no disponible | 35,0 % | 21,5 % | 14,0 % | 28,4 % |
| MATH-500 (Álgebra, 124 problemas) | 52,4 % | 53,8 % | 49,5 % | 48,0 % | 41,2 % | no disponible | no disponible | no disponible |
| GSM8K | 52,0 % | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en BF16; el autor indica que funciona en GPU de consumo con 4 GB de VRAM.
- GPU recomendadas: cualquier GPU de consumo moderna con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 3060 o superior); no se requieren A100 ni H100 dado el tamaño del modelo.
- Cabe con holgura en GPU de consumo: sí, incluso en portátiles con gráfica dedicada de entrada, y también en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: transformers (con `AutoModelForImageTextToText` y `torch_dtype=torch.bfloat16`), llama.cpp (se requiere build de `master` >= b12413 para soportar la arquitectura híbrida Qwen3.5) y Ollama importando el GGUF F16 localmente mediante un Modelfile.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | MATH-500 Álgebra | Licencia |
|---|---|---|---|---|---|
| RusNanoMath-800M | ~800M | 32.768 | 36,2 % | 52,4 % | Apache 2.0 |
| Gemma-2-2B | 2,6B | no disponible | 35,0 % | 41,2 % | Gemma |
| Llama-3.2-3B | 3,2B | no disponible | no disponible | 48,0 % | Llama 3.2 Community |
| Llama-3.2-1B | 1,2B | no disponible | 14,0 % | no disponible | Llama 3.2 Community |
| SmolLM2-1.7B | 1,7B | no disponible | 21,5 % | no disponible | Apache 2.0 |

RusNanoMath-800M ofrece la mejor relación tamaño/rendimiento del grupo en matemáticas, superando a modelos entre 2 y 4 veces mayores en MATH-500 global y acercándose a Llama-3.1-8B en álgebra, con la ventaja añadida de una licencia Apache 2.0 sin restricciones comerciales.

## Limitaciones y advertencias

- Los benchmarks provienen del autor del modelo y están marcados como no verificados; conviene replicarlos de forma independiente antes de tomar decisiones de producción.
- Rendimiento general limitado en matemáticas avanzadas: un 36,2 % en MATH-500 significa que falla en cerca de dos tercios de los problemas de competición; no sustituye a modelos grandes para problemas de nivel olimpiada difícil.
- Sesgos conocidos: no disponible. Al estar especializado en matemáticas vía SFT/SimPO, es previsible un rendimiento degradado en tareas generales de escritura o conocimiento general no matemático.
- Riesgo de alucinación: no documentado específicamente, pero como modelo sub-1B con decodificación greedy recomendada, puede producir cadenas de razonamiento plausibles pero incorrectas en problemas complejos.
- Idiomas limitados a ruso e inglés; no hay soporte documentado para castellano u otras lenguas.
- La arquitectura híbrida Qwen3.5 requiere versiones recientes de llama.cpp (>= b12413); builds antiguos no cargarán el GGUF.
- Licencia Apache 2.0: sin restricciones para uso comercial, aunque se debe conservar la atribución según los términos de la licencia.
- No se documentan tool calling, agentes ni modos de pensamiento explícitos; su uso en escenarios agénticos requeriría ingeniería de prompts propia.
- La model card contiene cierta inconsistencia en los identificadores de repositorio (RusMiniLM/RusNanoMath-800M frente a itismax0/RusNanoML-800M en los ejemplos de código), lo que conviene verificar al descargar.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/RusMiniLM/RusNanoMath-800M
