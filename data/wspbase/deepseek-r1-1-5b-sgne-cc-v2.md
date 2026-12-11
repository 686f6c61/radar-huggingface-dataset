# wspbase/deepseek-r1-1.5b-sgne-cc-v2

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2 es un parche de pesos (weight patch) publicado por Igor M. Zhuk bajo el espacio de nombres wspbase, que se aplica sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. No se trata de un modelo entrenado de forma convencional, sino de una edicion quirurgica de un subconjunto muy reducido de pesos mediante la tecnica denominada weight-space programming (WSP), sin gradientes ni reentrenamiento. El parche modifica 205 columnas nativas de SwiGLU en las capas L18 a L27 (314.418 pesos BF16 efectivos, un 0.0177% del total de parametros), sin tocar atencion, compuertas ni normalizaciones.

El interes del artefacto reside en su metodologia y en los resultados reportados por el autor: mejoras de +11.0 pp en MATH-500 y +14.2 pp en MBPP respecto al modelo base, con una reduccion notable del numero de tokens generados y de las respuestas sin cerrar. El repositorio es un espejo disperso y sin perdida en formato .safetensors del parche original, verificable mediante la herramienta wspflow.

Es relevante ahora porque ejemplifica una linea de investigacion emergente: la edicion de modelos en espacio de pesos como alternativa de bajo coste al fine-tuning y al RLHF, con artefactos pequenos (1.2 MB) y verificables criptograficamente. No obstante, la licencia es estrictamente no comercial y el modelo no cuenta con descargas ni validacion independiente en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B) con SwiGLU; el artefacto es un parche de pesos, no un modelo completo |
| Parametros totales | 1.500 millones (modelo base); parche efectivo de 314.418 pesos BF16 (0.0177%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (limite usado en la evaluacion del autor) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el parche esta en BF16 |
| Idiomas soportados | No disponible |
| Licencia | DOT SGNE Non-Commercial Research License v1.0 (uso no comercial); modelo base MIT |
| Formato de pesos | safetensors (formato wspflow-delta-safetensors-v2, 1.266.648 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only derivado de Qwen2.5-1.5B y destilado a partir de DeepSeek-R1, con capacidades de razonamiento de cadena larga. Sobre esa base, el parche SGNE-CC v2 no reentrena: aplica un delta aditivo en espacio de pesos (zero-gradient, weight-space programming) sobre 205 columnas especificas de mlp.down_proj en las capas L18-L27. De esas columnas, 135 corresponden a fronteras de salto de linea y 70 a puntuacion, lo que sugiere un objetivo de control de formato y terminacion de secuencia.

La verificacion reportada indica que 314.878 de 314.880 pesos editados coinciden a 0 ULP con el script de referencia, con dos escalares cercanos a cero que difieren hasta 1 ULP (max_abs_diff = 3.73e-09) por redondeo FP32. El autor declara un bloqueo de norma esferica kappa_BF16 = 0.99999339 (desviacion maxima < 0.03%), es decir, una perturbacion controlada que preserva la magnitud de los pesos. No se detalla la composicion del dataset de entrenamiento porque no hay entrenamiento supervisado convencional ni RLHF/DPO en este artefacto; la innovacion es el propio metodo de edicion y su verificabilidad.

## Capacidades

- Generacion de texto y razonamiento de cadena larga heredados del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento matematico: mejora reportada de +11.0 pp en MATH-500 (65.4% a 76.4%) con menos tokens generados.
- Generacion de codigo: mejora reportada de +14.2 pp en MBPP (53.3% a 67.5%).
- Control de formato y terminacion: reduccion de respuestas sin cerrar (de 139 a 16 en MATH-500 en modo greedy).
- Etiquetas think: el modelo base emplea etiquetas de razonamiento; el parche no altera esa capacidad.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este parche.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio): no disponibles; el modelo base es solo texto.

## Casos de uso

- Investigacion en edicion de modelos: aplicar el parche con wspflow sobre el modelo base para estudiar como una perturbacion de 0.0177% de los pesos altera el comportamiento de razonamiento y formato; es adecuado por su trazabilidad (SHA-256 y verificacion a 0 ULP).
- Evaluacion de metodos zero-gradient frente a fine-tuning: comparar coste computacional y resultados del parche con un SFT equivalente sobre MATH-500 y MBPP.
- Reproducibilidad de resultados: validar las cifras del preprint Hexagon 2611.00955v1 aplicando el delta y ejecutando los mismos benchmarks con T=0 y presence_penalty=0.
- Prototipado de asistentes matematicos de bajo coste: desplegar el modelo parcheado en una GPU consumer para tareas de resolucion de problemas con contexto de hasta 32.768 tokens.
- Generacion de codigo asistida en entornos de investigacion: usar la mejora en MBPP para tareas de sintesis de funciones Python en pipelines internos no comerciales.
- Estudio de terminacion de secuencias: analizar como las columnas de frontera de salto de linea y puntuacion afectan a la longitud y cierre de las respuestas en modelos de razonamiento.
- Docencia y experimentacion: ilustrar en cursos de interpretabilidad y edicion de redes el efecto de modificar un subconjunto minimo de pesos.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Base | SGNE-CC v2 | Delta |
|---|---|---|---|---|
| MATH-500 (500) | Greedy T=0 | 65.4% (11.0k tokens, 139 sin cerrar) | 76.4% (4.7k tokens, 16 sin cerrar) | +11.0 pp (p = 7.72e-09) |
| MBPP (120) | Greedy T=0 | 53.3% (13.1k tokens) | 67.5% (3.6k tokens) | +14.2 pp (p = 9.11e-04) |
| Pooled (1.054) | Greedy T=0 | 60.5% (10.8k tokens, 305 sin cerrar) | 69.5% (4.0k tokens, 41 sin cerrar) | +9.0 pp (p = 6.07e-10) |
| Pooled (1.054) | Sampling T=0.6 | 72.3% (4.7k tokens, 29 sin cerrar) | 73.3% (3.1k tokens, 4 sin cerrar) | +1.0 pp |

Datos aportados por el autor del parche; no se dispone de replicacion independiente en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1.5B requiere aproximadamente 3 GB en BF16/FP16 y alrededor de 1-1.5 GB en cuantizacion de 4 bits (estimacion estandar para 1.5B; no confirmada en la model card).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) es suficiente; en datacenter, A100 o H100 quedan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: el parche se aplica con wspflow (pip install wspflow; wspflow verify / wspflow apply) y el modelo resultante puede servirse con vLLM, llama.cpp, Ollama o TGI, aunque estas herramientas no se mencionan en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor reporta reduccion de tokens generados (de 11.0k a 4.7k en MATH-500), lo que implicaria menor latencia efectiva, pero no se aportan medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (greedy) | MBPP (greedy) | Licencia |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.5B | 32.768 | 65.4% | 53.3% | MIT |
| DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2 | 1.5B + parche 0.0177% | 32.768 | 76.4% | 67.5% | No comercial (DOT SGNE v1.0) |
| Alternativas de 1.5B-2B (p. ej. Qwen2.5-1.5B-Instruct, Llama-3.2-1B) | 1-2B | variable | No disponible en la informacion proporcionada | No disponible | Variable |

No se dispone de datos de benchmarks de terceros para establecer una comparativa independiente; las cifras del parche proceden unicamente del autor.

## Limitaciones y advertencias

- Licencia estrictamente no comercial: DOT SGNE Non-Commercial Research License v1.0, solo para investigacion y evaluacion personal; no se concede licencia de patente para uso comercial.
- Artefacto sin validacion independiente: 0 descargas y 0 likes en el momento de la ficha; los resultados no han sido replicados por terceros.
- Es un parche, no un modelo autonomo: requiere el modelo base DeepSeek-R1-Distill-Qwen-1.5B y la herramienta wspflow para aplicarse.
- Riesgo de alucinacion: inherente a los modelos de razonamiento destilados de 1.5B; el parche no lo elimina y no se documentan evaluaciones de veracidad.
- Sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base.
- Limitaciones de idioma: no se especifican idiomas soportados; el modelo base esta orientado principalmente al ingles.
- Caveat de produccion: el metodo modifica solo columnas de mlp.down_proj en L18-L27, por lo que la robustez fuera de los dominios evaluados (matematicas y codigo) es desconocida.
- Referencias del autor (DOI de Zenodo, preprint en hexagonmath.org) no verificables de forma independiente en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wspbase/deepseek-r1-1.5b-sgne-cc-v2
- Repositorio original del parche: https://huggingface.co/Nondual-Observer/DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2
- GitHub: https://github.com/Nondual-Observer/deepseek-r1-1.5b-sgne-cc-v2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Preprint (v1 + v2): https://hexagonmath.org/abs/2611.00955v1
- PDF del preprint: https://hexagonmath.org/pdf/2611.00955v1
- Zenodo DOI: https://doi.org/10.5281/zenodo.24398165
- Zenodo Concept DOI: https://doi.org/10.5281/zenodo.24398164
- ORCID del autor: https://orcid.org/0009-0003-1670-8388
