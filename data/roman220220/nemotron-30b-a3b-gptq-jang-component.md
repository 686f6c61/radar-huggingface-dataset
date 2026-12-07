# roman220220/nemotron-30b-a3b-gptq-jang-component

## Resumen

Nemotron-3.5-Lightning-30B-A3B es un modelo de lenguaje de NVIDIA construido sobre la arquitectura NemotronH, una combinación híbrida de capas Mamba2, atención transformer clásica y mezcla de expertos (MoE). Con 31.577.935.872 parámetros totales y 52 capas, está diseñado para ofrecer un equilibrio entre eficiencia de inferencia y capacidad de razonamiento, aprovechando que solo una fracción de sus expertos se activa por token.

La ficha que nos ocupa no es el modelo original en BF16, sino una cuantización GPTQ de precisión mixta publicada por el usuario roman220220 bajo el identificador `roman220220/nemotron-30b-a3b-gptq-jang-component`. El autor aplica una asignación de bits por tipo de componente inspirada en la receta JANG_2L-CRACK (8 bits para atención y shared experts, 6 bits para Mamba y embeddings, 4/3 bits para los expertos enrutados) y la combina con su propia calibración Hessiana GPTQ, logrando un peso medio de 4,237 bits y un tamaño en disco de aproximadamente 16 GB. El resultado es un artefacto orientado a MLX, pensado para ejecutarse en Apple Silicon, que reduce drásticamente los requisitos de memoria frente al BF16.

Su relevancia actual radica en que demuestra que la calibración GPTQ aporta valor real sobre una buena estrategia de asignación de bits: en wikitext-2-raw alcanza una perplejidad de 5,24 frente a 5,11 del BF16 de referencia y 5,43 de la versión JANG de terceros. Es, por tanto, una opción práctica para desplegar un modelo MoE de 30B en hardware de consumo con pérdida de calidad medida y acotada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NemotronH híbrida: Mamba2 + atención + MoE, 52 capas |
| Parámetros totales | 31.577.935.872 (según safetensors) |
| Parámetros activos | no disponible (modelo MoE con 128 expertos enrutados por bloque; número exacto de activos no indicado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GPTQ de precisión mixta: 8 bits (q/k/v/o_proj, shared_experts, lm_head), 6 bits (mamba in_proj/out_proj, embeddings), 4 bits (switch_mlp.fc1), 3 bits (switch_mlp.fc2); grupo de 64; media 4,237 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement v1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (MLX), cuantización GPTQ affine |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura NemotronH, una pila de 52 capas que intercala bloques Mamba2 (modelos de espacio de estados) con capas de atención y bloques MoE. La componente MoE concentra la mayor parte de los parámetros: los expertos enrutados representan aproximadamente el 93 % del total, con 128 expertos por bloque y un par de shared experts que se activan siempre. Esta distribución es la que motiva la estrategia de cuantización: se asignan más bits a los componentes pequeños en número de parámetros (atención, shared experts, lm_head) y menos a la gran bolsa de parámetros que son los expertos enrutados.

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no se proporciona información en la documentación disponible. La innovación técnica de esta ficha concreta reside en el proceso de cuantización: el autor reconstruye la asignación de bits de la release JANG_2L-CRACK a partir de su `config.json` público y la aplica mediante su propio pipeline GPTQ con compensación de error basada en Hessianas, en lugar del RTN ingenuo que atribuye a JANG. El proceso se documenta en el repositorio `rromenskyi/quant-ternary`, incluyendo la corrección de un bug de nomenclatura en `switch_mlp.fc1`/`fc2`.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Nemotron-3.5-Lightning-30B-A3B.
- Capacidad de mezcla de expertos con enrutamiento por token, lo que reduce el coste computacional por token frente a un denso de tamaño equivalente.
- Procesamiento de contexto largo: la componente Mamba2 está diseñada para secuencias largas, aunque la longitud exacta de contexto no se documenta en esta ficha.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.
- Ejecución local en Apple Silicon mediante MLX y la aplicación LLMTray, con API compatible con OpenAI.

## Casos de uso

- Asistente de chat local en macOS: el modelo se ejecuta con `mlx-lm` o dentro de LLMTray, procesando conversaciones multi-turno sin enviar datos a la nube; encaja por su tamaño de ~16 GB y su soporte nativo para Apple Silicon.
- Servidor de API compatible con OpenAI en estaciones de trabajo Mac: LLMTray expone un endpoint compatible que permite integrar el modelo en herramientas existentes que ya consumen la API de OpenAI, sin cambiar el código cliente.
- Prototipado de agentes locales: al poder servirse como API local, se puede conectar a frameworks de agentes para tareas de automatización en el escritorio, manteniendo la privacidad de los datos.
- Evaluación de técnicas de cuantización: investigadores pueden usar esta ficha como referencia para comparar GPTQ con calibración Hessiana frente a RTN y frente a recetas posicionales o de sensibilidad, usando la tabla de perplejidad publicada.
- Generación de texto asistida en entornos con recursos limitados: con ~16 GB en disco y una media de 4,237 bits/peso, cabe en equipos Apple Silicon de gama alta donde un BF16 de 30B no cabría con holgura.
- Desarrollo y pruebas de pipelines MLX: sirve como modelo de prueba para validar kernels affine de MLX, conversión de recetas y flujos de cuantización antes de desplegar en producción.
- Investigación sobre arquitecturas híbridas Mamba2 + atención + MoE: permite estudiar el comportamiento de estos modelos bajo cuantización agresiva de los expertos enrutados sin necesidad de hardware de datacenter.

## Benchmarks y rendimiento

Los únicos datos publicados son de perplejidad sobre wikitext-2-raw (20 fragmentos de 512 tokens, offset de un cuarto):

| Modelo | Perplejidad |
|---|---|
| BF16 (referencia, precisión completa) | 5,11 |
| Esta ficha (asignación JANG + GPTQ propio) | 5,24 |
| JANG_2L-CRACK (terceros, misma asignación, RTN presunto) | 5,43 |
| Receta posicional `mixed_3_6` del proyecto | 5,81 |
| Receta de sensibilidad `smart_3_6` del proyecto | 5,90 |
| GPTQ uniforme de 3 bits | 6,24 |
| RTN uniforme de 3 bits (sin calibración) | 6,54 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB de pesos en disco; en memoria unificada de Apple Silicon se necesita un margen adicional para el KV cache y las activaciones, por lo que se recomienda al menos 24 GB de memoria unificada.
- GPU recomendadas: el formato es MLX, por lo que el destino natural son chips Apple Silicon (series M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra). Para GPUs NVIDIA no se proporcionan pesos compatibles en esta ficha.
- ¿Cabe en GPU de consumo? En Apple Silicon de gama alta sí; en GPUs NVIDIA de consumo no se indica compatibilidad con este artefacto MLX concreto.
- Opciones de despliegue: `mlx-lm` (comando `python -m mlx_lm.generate`), la aplicación LLMTray con API compatible con OpenAI, y el pipeline de conversión del repositorio `rromenskyi/quant-ternary`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Perplejidad (wikitext-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta ficha (GPTQ JANG component) | 31,58 B totales | no disponible | 4,237 bits/peso media | 5,24 | OpenMDW 1.1 | Hugging Face, MLX |
| JANG_2L-CRACK | 31,58 B totales (mismo base) | no disponible | 3,73 bits/peso affine (MLX) | 5,43 | no disponible | Terceros, MLX |
| Nemotron-3.5-Lightning-30B-A3B BF16 | 31,58 B totales | no disponible | BF16 | 5,11 | OpenMDW 1.1 | Hugging Face, NVIDIA |
| GPTQ uniforme 3 bits (mismo proyecto) | 31,58 B totales | no disponible | 3 bits uniforme | 6,24 | OpenMDW 1.1 | Repositorio del autor |

## Limitaciones y advertencias

- La perplejidad de 5,24 frente a 5,11 del BF16 indica una degradación medible, aunque pequeña, de la calidad; en tareas sensibles a la precisión (matemáticas, código) el efecto puede ser mayor que en texto general.
- La cuantización agresiva de los expertos enrutados (3-4 bits) puede afectar de forma desigual a distintos dominios; no se han publicado evaluaciones por tarea.
- El formato es exclusivamente MLX, lo que limita su uso a Apple Silicon; no hay pesos GGUF ni safetensors estándar para GPUs NVIDIA en esta ficha.
- No se documentan los idiomas soportados ni el comportamiento multilingüe del modelo base.
- No se documenta la longitud de contexto efectiva ni el soporte de tool calling o agentes; conviene validar estas capacidades antes de usarlas en producción.
- La licencia OpenMDW 1.1 es la del modelo base; es necesario revisar sus términos para uso comercial, ya que la model card remite al archivo `LICENSE` del repositorio.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual para esta cuantización.
- La ficha tiene muy poca tracción (67 descargas, 1 like) y fue creada en septiembre de 2026; no cuenta con validación independiente más allá de los datos del autor.
- El proceso de cuantización se apoya en una asignación de bits reconstruida a partir del `config.json` de un tercero; si esa reconstrucción es incorrecta, la receta podría no reproducirse exactamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roman220220/nemotron-30b-a3b-gptq-jang-component
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio del pipeline de cuantización: https://github.com/rromenskyi/quant-ternary
- LLMTray (aplicación macOS): https://www.ipsupport.us/llmtray/
- Descarga de LLMTray: https://github.com/ipsupport-llc/llmtray/releases/latest/download/LLMTray-Full.dmg
- Repositorio de LLMTray en GitHub: https://github.com/ipsupport-llc/llmtray
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- IPSupport: https://www.ipsupport.us
- Documentación de metodología (referenciada en la model card): `docs/session_findings_2026-09-11.md`, sección 7q, dentro del repositorio `quant-ternary`
