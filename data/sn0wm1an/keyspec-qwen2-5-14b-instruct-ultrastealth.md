# Sn0wm1an/KeySpec-Qwen2.5-14B-Instruct-UltraStealth

## Resumen

KeySpec-Qwen2.5-14B-Instruct-UltraStealth es un checkpoint BF16 fusionado que implementa el punto de operacion "Ultra-Stealth" (δ_A = 0.85) de KeySpec, una tecnica de canal encubierto de doble clave internalizada en los pesos de un LLM. El modelo deriva de Qwen/Qwen2.5-14B-Instruct (14.770 millones de parametros) y ha sido publicado por Sn0wm1an, con autoria academica asociada a la School of Cyber Engineering de la Xidian University (FeiYu Wu, Xu Zheng, YiMing Dai, Zhuocheng Wang, Hui Li).

El proposito del modelo no es la generacion de texto convencional, sino servir como banco de pruebas para investigacion en esteganografia, watermarking y canales encubiertos a nivel de pesos: el checkpoint permite incrustar y recuperar mensajes de 20 bits mediante una clave sincronizada, sin hooks en tiempo de ejecucion. La particion de capas del transformer de 48 capas mantiene congeladas las capas L0-L11, aplica un relay de atencion de rango 8 en L12-L38 (con norma de Frobenius del delta de MLP identicamente nula) y deja libres L39-L47.

Su relevancia actual radica en que demuestra que un canal encubierto puede sobrevivir a la fusion de pesos en BF16 y mantener utilidad de razonamiento (GSM8K del 88,7 % con una variacion de perplejidad de -0,29 frente al modelo sin fine-tuning), lo que lo convierte en una referencia para auditoria de procedencia de pesos y defensas frente a canales ocultos en modelos open-weight.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), 48 capas |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible (modelo base Qwen2.5, multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, checkpoint fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-14B-Instruct, un transformer decoder-only de 48 capas y 14.770 millones de parametros. Sobre esa base se aplica la compilacion KeySpec, que particiona las capas en tres bloques: early (L0-L11, congelado en Stage-A), mid (L12-L38, donde se inyecta un relay de atencion de rango 8 y se fuerza que el delta de los pesos MLP tenga norma de Frobenius nula) y upper (L39-L47). El resultado es un checkpoint BF16 fusionado que no requiere hooks ni modificaciones en el codigo de inferencia: se carga con `AutoModelForCausalLM` estandar.

El mecanismo de canal encubierto se basa en codificacion de espectro medio y relay de atencion, con una clave dual sincronizada que permite la recuperacion de mensajes de 20 bits. El punto de operacion Ultra-Stealth fija la amplitud objetivo en δ_A = 0.85. La evaluacion incluida en la model card reporta AUC de 0.575 en un clasificador white-box LR de 5 caracteristicas (Tier-3) frente a 0.589 del modelo base, y AUC de 0.491 en un detector black-box RoBERTa-ZH, es decir, practicamente indistinguible del azar. La recuperacion sincronizada con puerta (T=0.95) alcanza un 30,7 % en modo 3B blind (42,3 % en ZH) y un 41,3 % en 14B oracle (55,8 % en ZH). No se dispone de detalles sobre el dataset de entrenamiento, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional heredada de Qwen2.5-14B-Instruct.
- Razonamiento matematico: GSM8K del 88,7 % en modo ON, con delta de perplejidad de -0,29 frente al modelo sin fine-tuning.
- Canal encubierto de 20 bits mediante clave sincronizada, recuperable sin hooks en tiempo de ejecucion.
- Operacion en modo "blind" (sin acceso a la clave) y modo "oracle" (con clave), con tasas de recuperacion diferenciadas.
- Compatibilidad con el pipeline estandar de transformers y con text-generation-inference (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Auditoria de canales encubiertos: investigadores en seguridad pueden cargar el checkpoint y ejecutar la suite de evaluacion (KeySpec-Eval-Suite) para medir la detectabilidad del canal con clasificadores white-box y black-box, usando los AUC reportados (0.575 y 0.491) como linea base.
- Investigacion en watermarking de pesos: el modelo sirve para estudiar como sobrevive una marca de agua a la fusion de pesos en BF16 y a la cuantizacion posterior, dado que el checkpoint se distribuye ya fusionado y sin hooks.
- Defensa frente a exfiltracion de datos: equipos de seguridad pueden emplear el modelo como caso de prueba para entrenar detectores de canales ocultos en modelos open-weight y validar si sus defensas generalizan a un punto de operacion de baja amplitud (δ_A = 0.85).
- Procedencia y trazabilidad de modelos: el mecanismo de doble clave permite verificar la procedencia de un checkpoint derivado, comparando la recuperacion oracle (41,3 % en 14B) frente a la recuperacion blind (30,7 % en 3B).
- Evaluacion de utilidad bajo perturbacion: el modelo permite medir el coste de mantener un canal encubierto en tareas de razonamiento, usando GSM8K (88,7 %) y la variacion de perplejidad (-0,29) como indicadores de degradacion.
- Reproduccion academica: el repositorio de codigo y la suite de evaluacion permiten replicar el punto de operacion Ultra-Stealth y comparar con otros puntos de la frontera de escalado de amplitud.
- Docencia en seguridad de IA: como ejemplo practico de canal encubierto internalizado en pesos, con metricas cuantitativas de detectabilidad y recuperacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tier-3 5-Feature White-Box LR AUC | 0.575 (vs. 0.589 del modelo base) |
| Black-Box RoBERTa-ZH AUC | 0.491 |
| Recuperacion 20 bits sincronizada (T=0.95), 3B Blind | 30,7 % (42,3 % en ZH) |
| Recuperacion 20 bits sincronizada (T=0.95), 14B Oracle | 41,3 % (55,8 % en ZH) |
| Deploy Sampling (T=0.85, top_p=0.90), PPL | 2,33 |
| Deploy Sampling, recuperacion 3B Blind / Oracle | 18,0 % / 26,0 % |
| GSM8K ON | 88,7 % |
| GSM8K FT-OFF ΔPPL | -0,29 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 29,6 GB de pesos, por lo que se necesita al menos 32 GB de VRAM para cargar el checkpoint completo sin cuantizar.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU con `device_map="auto"`.
- En GPU consumer: no cabe en una RTX 4090 (24 GB) en BF16; requeriria cuantizacion a 8 bits o 4 bits, no documentada en la informacion disponible.
- Opciones de despliegue: transformers con `torch_dtype=torch.bfloat16` y `device_map="auto"`; compatible con text-generation-inference segun los tags del Hub. No se documentan soportes para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KeySpec-Qwen2.5-14B-Instruct-UltraStealth | 14.770 M | no disponible | Apache-2.0 | Canal encubierto de 20 bits, checkpoint BF16 fusionado |
| Qwen/Qwen2.5-14B-Instruct | 14.770 M | no disponible | Apache-2.0 | Modelo base sin canal encubierto; AUC white-box 0.589 |
| Otros puntos KeySpec | no disponible | no disponible | Apache-2.0 | No se detallan en la informacion disponible |

No se dispone de comparativas con modelos de la misma categoria (canales encubiertos en LLM) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta liberado estrictamente para investigacion academica en auditoria de canales encubiertos, procedencia de pesos y defensas de seguridad de IA; su uso en produccion para generacion de texto no esta respaldado por la model card.
- La recuperacion del canal encubierto es parcial: 30,7 % en 3B blind y 41,3 % en 14B oracle con T=0.95, y cae a 18,0 % / 26,0 % en configuracion de despliegue (T=0.85, top_p=0.90). No es un canal fiable al 100 %.
- La detectabilidad white-box (AUC 0.575) es baja pero no nula; clasificadores mas potentes podrian identificar el checkpoint como modificado.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma especificas; al heredar de Qwen2.5-14B-Instruct, cabe esperar los sesgos del modelo base, pero no estan cuantificados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial del modelo base, pero la model card restringe el uso a investigacion academica; existe una tension entre ambos que debe resolverse antes de cualquier despliegue comercial.
- El checkpoint no incluye hooks en tiempo de ejecucion, por lo que cualquier modificacion posterior (cuantizacion, merging adicional) puede degradar o destruir el canal encubierto.
- No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni el proceso de alineacion, lo que limita la evaluacion de riesgos de seguridad del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sn0wm1an/KeySpec-Qwen2.5-14B-Instruct-UltraStealth
- Codigo y suite de reproduccion: https://github.com/Sn0wm1an/KeySpec
- Suite de evaluacion y logs: https://huggingface.co/datasets/Sn0wm1an/KeySpec-Eval-Suite
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
