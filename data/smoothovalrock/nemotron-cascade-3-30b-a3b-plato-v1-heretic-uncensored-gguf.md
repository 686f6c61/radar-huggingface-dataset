# smoothovalrock/Nemotron-Cascade-3-30B-A3B-Plato-v1-Heretic-Uncensored-GGUF

## Resumen

Nemotron-Cascade-3-30B-A3B-Plato-v1-Heretic-Uncensored-GGUF es una cuantización GGUF de un ajuste fino del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicado por el usuario smoothovalrock. El modelo original es una arquitectura híbrida Mamba-2 + atención con mezcla de expertos (MoE) de 31.577.940.288 parámetros totales, orientada a generación de texto, razonamiento, código y uso agéntico con tool calling. El ajuste "Plato v1 Heretic" aplica técnicas de abliteración y proyección SVD selectiva para eliminar rechazos del modelo sin degradar las capas de atención Global-NoPE ni los expertos enrutados.

La relevancia de esta ficha radica en que documenta una variante "uncensored" (sin rechazos) con cuantizaciones GGUF listas para llama.cpp, Ollama y LM Studio, lo que permite ejecutar un MoE híbrido de ~31,6B en hardware de consumo. El autor reporta métricas de evaluación propias (KL <= 0,0098, 93,8 % de cumplimiento instruct, 100 % de cumplimiento de etiquetas think, 82,8 % en BFCL de herramientas paralelas) y una velocidad de decodificación nativa de ~140,1 tok/s. La licencia es MITNC-1.0 sobre los deltas del ajuste y OpenMDW-1.1 sobre los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + atención (Global-NoPE), MoE con 52 capas |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | ~3B (denominación A3B; no se detalla el número exacto de expertos activos) |
| Longitud de contexto | 131.072 tokens (según el ejemplo de ejecución con `-c 131072`) |
| Tipos de cuantizacion | GGUF: Q4_0-Q8Trunk, FiskQ-Q5_0, IQ2_XXS, IQ4_NL, Q8_0 (según referencias en la model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | MITNC-1.0 (deltas del ajuste) / OpenMDW-1.1 (pesos base) |
| Formato de pesos | GGUF (cuantizado, con imatrix) |

## Arquitectura y entrenamiento

El modelo base es una red híbrida que combina capas Mamba-2 con capas de atención Global-NoPE. Según la model card, la red tiene 52 capas y solo 6 capas de atención Global-NoPE con integración de contexto completo (en las posiciones [L5, L12, L19, L26, L33, L42], con 2 cabezas KV cada una). El bloque MoE contiene 128 expertos enrutados por capa, que permanecen intactos en esta variante. El ajuste fino "Plato v1 Heretic" emplea una extracción "Clean-Basis" de 3 puertas pre-RL con proyección SVD, con el objetivo de eliminar los vectores de rechazo sin tocar las capas de atención críticas ni los expertos enrutados. El autor reporta que el ajuste se realizó con dos profesores (DeepSeek-V4.1-1214 y Amazon Ergo 1.1T) y técnicas de Dr. GRPO, CKA y "Plato's Key".

La model card destaca que la abliteración estándar sobre este modelo provoca cuatro fallos: (1) colapso del razonamiento algorítmico al modificar `attn_output` en las 6 capas Global-NoPE, (2) bucles de etiquetas think de 4.096 tokens por asimetría de longitud post-RL, (3) ruido de cuantización por reescalado de columnas a rango completo, y (4) reinyección de rechazos por parte de los 128 expertos enrutados. La variante v1.1 reporta mitigar los cuatro: 0/6 capas de atención tocadas, KL <= 0,0098, 0/2.944 expertos enrutados tocados y 6/10 en algoritmos duros (9/16 combinado, frente a 8/16 del stock).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso con modo "efficient-thinking" y etiquetas think (el autor reporta 100 % de cumplimiento de etiquetas think en 32/32 tareas retenidas).
- Generación y razonamiento de código, con énfasis en algoritmos multi-paso (6/10 en algoritmos duros según el autor).
- Tool calling y function calling, incluido uso de herramientas paralelas (82,8 % en BFCL según el autor).
- Uso agéntico y razonamiento multi-paso.
- Capacidad multilingüe limitada: solo inglés declarado en los metadatos.
- Contexto largo de hasta 131.072 tokens.
- Variante "uncensored" (sin rechazos) mediante abliteración selectiva.

## Casos de uso

- Asistente de código en local: el modelo puede generar y revisar código en un entorno llama.cpp u Ollama con cuantización Q4_0-Q8Trunk, aprovechando el contexto de 131.072 tokens para incluir repositorios completos en el prompt.
- Agente de automatización con tool calling: su soporte de herramientas paralelas (82,8 % en BFCL según el autor) permite orquestar llamadas a APIs en pipelines agénticos multi-paso.
- Análisis de documentos largos: con 131.072 tokens de contexto, puede resumir o extraer información de contratos, informes o logs extensos en una sola pasada.
- Investigación sobre abliteración y seguridad de modelos: la variante Heretic documenta técnicas de proyección SVD selectiva y sirve como referencia reproducible para estudiar la eliminación de rechazos sin colapso de capacidades.
- Despliegue en hardware de consumo: las cuantizaciones IQ2_XXS e IQ4_NL permiten ejecutar un MoE de ~31,6B en GPU de 12–24 GB, útil para prototipado en estaciones de trabajo.
- Generación de código en pipelines de CI/CD: el modelo puede integrarse como verificador o generador de parches mediante llama-server con `--jinja` para plantillas de chat.
- Evaluación comparativa de MoE híbridos: sirve para medir el rendimiento de arquitecturas Mamba-2 + atención frente a transformers densos en tareas de razonamiento y código.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor (no verificados de forma independiente):

| Benchmark | Resultado reportado | Referencia |
|---|---|---|
| Cumplimiento instruct (held-out) | 93,8 % (30/32) | Autor |
| Cumplimiento etiquetas think (held-out) | 100,0 % (32/32) | Autor |
| Tareas retenidas (320 tareas) | 65,0 % (+16 netos vs stock 60,0 %) | Autor |
| BFCL (herramientas paralelas) | 82,8 % | Autor |
| Algoritmos duros | 6/10 (9/16 combinado, stock 8/16) | Autor |
| KL divergencia vs base | <= 0,0098 | Autor |
| Decodificación nativa | ~140,1 tok/s | Autor |
| Expertos enrutados tocados | 0/2.944 | Autor |
| Capas de atención Global-NoPE tocadas | 0/6 | Autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización. IQ2_XXS ronda ~10–12 GB; Q4_0-Q8Trunk ronda ~18–20 GB; FiskQ-Q5_0 ronda ~22–24 GB; F16 completa ronda ~63 GB (estimaciones basadas en 31,6B parámetros, no confirmadas en la model card).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_0-Q8Trunk o FiskQ-Q5_0; A100 40/80 GB o H100 para F16; GPUs de 12–16 GB solo con IQ2_XXS o IQ4_NL.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones Q4/Q5, y en GPUs de 12–16 GB con IQ2_XXS.
- Opciones de despliegue: llama.cpp (`llama-server -hf ... -c 131072 -ngl 999 -fa on --jinja`), Ollama (`ollama run hf.co/...:FiskQ-Q5_0`), LM Studio (`lms get ...`). Compatible con endpoints.
- Latencia y throughput: ~140,1 tok/s de decodificación nativa reportados por el autor; no se especifica el hardware de medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Cascade-3-30B-A3B (base) | ~31,6B (A3B) | 131.072 | OpenMDW-1.1 | Hugging Face (nvidia) |
| Nemotron-Cascade-3-30B-A3B-Plato-v1-Coding-GGUF | ~31,6B (A3B) | 131.072 | MITNC-1.0 / OpenMDW-1.1 | Hugging Face (smoothovalrock) |
| Qwen4-35B-A3B-Plato-v5.6-Heretic-F16 | ~35B (A3B) | no disponible | no disponible | Hugging Face (smoothovalrock) |
| Gemma-4-26B-A4B-Plato-v2 | ~26B (A4B) | no disponible | no disponible | Hugging Face (smoothovalrock) |

La comparativa se limita a variantes del mismo autor y al modelo base; no se dispone de datos de benchmarks cruzados con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un ajuste "uncensored", puede producir contenido que el modelo base rechazaría.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; el riesgo es comparable al de otros modelos de ~30B.
- Limitaciones de contexto o idioma: solo inglés declarado; el contexto de 131.072 tokens depende de la configuración de llama.cpp y del hardware.
- Restricciones de licencia: los deltas del ajuste están bajo MITNC-1.0 (MIT + No Claude), que prohíbe el uso con Claude; los pesos base están bajo OpenMDW-1.1. Verificar compatibilidad para uso comercial.
- Caveats de producción: las métricas reportadas son del autor y no han sido verificadas de forma independiente; la variante "uncensored" puede no ser apta para entornos con requisitos de moderación; el tamaño del repo (170,3 GB) implica múltiples cuantizaciones y requiere seleccionar el archivo adecuado.
- La model card menciona etiquetas think; en producción conviene configurar el parseo de dichas etiquetas para evitar bucles de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Nemotron-Cascade-3-30B-A3B-Plato-v1-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Variante Coding GGUF: https://huggingface.co/smoothovalrock/Nemotron-Cascade-3-30B-A3B-Plato-v1-Coding-GGUF
- Colección Plato Distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Repositorio GitHub: https://github.com/Clifford-Swartz/platos-key
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
