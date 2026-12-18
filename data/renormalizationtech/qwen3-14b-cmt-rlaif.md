# RenormalizationTech/Qwen3-14B-CMT-RLAIF

## Resumen

Qwen3-14B-CMT-RLAIF es un adaptador LoRA de tipo PEFT desarrollado por RenormalizationTech sobre el modelo base Qwen/Qwen3-14B. Su objetivo es especializar al modelo en la predicción de coeficientes de energía exactos hasta segundo orden en teoría de perturbaciones no degenerada, una tarea de física cuántica computacional con verificación matemática estricta.

El adaptador se entrenó mediante RLAIF (reinforcement learning from AI feedback) con GRPO. Dos profesores de IA (modelos locales en Ollama: gemma4:31b y qwen3.8:27b-q4_K_M) seleccionaron problemas candidatos por consenso y el pipeline verificó cada respuesta contra referencias exactas calculadas de forma independiente. El adaptador reporta una mejora de +7,81 puntos porcentuales sobre el modelo base congelado en el panel de validación preespecificado (59,4% frente a 51,6%), aunque el intervalo de confianza pareado al 95% incluye cero.

Es relevante como ejemplo de especialización de bajo coste (LoRA de rango 8 sobre 14B) en un dominio técnico con verificación automática, y también por su transparencia metodológica: publica controles de formato, semillas alternativas y análisis de intervalos que cuestionan parte de la ganancia atribuida a las etiquetas correctas frente al mero formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-14B) con adaptador LoRA sobre proyecciones query, key, value y output |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 8 y alpha 16; el base Qwen3-14B tiene 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (presupuesto de decodificacion de 3.072 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se aplica en FP32 sobre base BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); base en safetensors BF16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8, alpha 16 y dropout 0 aplicado a las proyecciones de atención query, key, value y output del modelo base Qwen/Qwen3-14B (commit fijado `40c069824f4251a91eefaf281ebe4c544efd3e18`). La inferencia carga el base congelado en BF16 y aplica los pesos LoRA en FP32. No se modifica el resto de la arquitectura ni el tokenizador o la plantilla de chat.

El entrenamiento usó GRPO sobre 48 problemas durante 12 actualizaciones, con 4 respuestas muestreadas por problema (temperatura 0,6, top-k 20, top-p 0,95). Los profesores locales en Ollama (gemma4:31b y qwen3.8:27b-q4_K_M) coincidieron en 96 de 106 claves candidatas, y el pipeline exigió que todas las claves acordadas coincidieran con las referencias exactas. La recompensa era binaria: 1 si la respuesta terminaba con un bloque final válido con los tres coeficientes correctos antes del límite de tokens, 0 en cualquier otro caso. Se estandarizaron las recompensas dentro de cada grupo de cuatro; el objetivo recortado usó probabilidades renormalizadas tras top-k y top-p y excluyó los tokens de cierre forzados. Optimizador AdamW con tasa de aprendizaje 0,0001, recorte de ratio 0,2 y coeficiente de penalización KL de 0,04. El checkpoint publicado corresponde a la semilla 1.

La decodificación reservada permite 2.816 tokens iniciales; si el razonamiento sigue abierto en ese límite, el decodificador inserta dos tokens de cierre y deja hasta 254 tokens para la respuesta, con un presupuesto total de 3.072 tokens. Sin reserva de respuesta, las 256 respuestas del adaptador y las 256 del base congelado alcanzaron el límite de 3.072 tokens.

## Capacidades

- Generación de texto con razonamiento extendido (etiquetas think) dentro del presupuesto de decodificación.
- Resolución de problemas de teoría de perturbaciones no degenerada: cálculo de coeficientes de energía exactos hasta segundo orden a partir de energías no perturbadas y matriz de perturbación.
- Salida estructurada en JSON dentro de un bloque final con formato estricto (tres coeficientes racionales).
- Especialización en un dominio técnico concreto (física cuántica computacional), no un modelo generalista mejorado.
- Herencia de las capacidades del base Qwen3-14B, aunque el adaptador no fue evaluado en otras tareas.
- Soporte de tool calling y agentes: no disponible en la información proporcionada para este adaptador.
- Capacidades multilingües: no disponible.

## Casos de uso

- Cálculo asistido de coeficientes perturbativos: dado un Hamiltoniano de dos niveles o de mayor dimensión con energías no perturbadas y matriz de perturbación, el adaptador genera los coeficientes racionales hasta segundo orden en formato JSON verificable. Adecuado porque fue entrenado y evaluado exactamente en esa tarea con verificación matemática independiente.
- Generación de datos sintéticos de física: usar el adaptador para producir pares problema-respuesta que luego se validan con un verificador simbólico, aprovechando la tasa de acierto exacto del 59,4% en validación para filtrar y ampliar datasets de entrenamiento.
- Evaluación de pipelines RLAIF: servir como caso de referencia reproducible para estudiar cómo el formato de recompensa (formato frente a etiqueta correcta) afecta al rendimiento, dado que el autor publica controles de formato y semillas alternativas.
- Integración en cuadernos de investigación: el script de inferencia acepta un prompt propio con energías, matriz y formato de respuesta, por lo que se puede usar como asistente dentro de flujos de cálculo simbólico con revisión humana posterior.
- Estudio de especialización con LoRA de bajo rango: el adaptador (rango 8) demuestra que se puede ajustar un 14B con recursos modestos (una RTX A6000 de 48 GB) para una tarea técnica acotada, útil como plantilla metodológica.
- Benchmark interno de verificación estricta: el pipeline de evaluación con verificador matemático y métricas de respuestas malformadas o truncadas sirve como modelo para diseñar evaluaciones de modelos en dominios con respuesta exacta.
- Docencia y divulgación de teoría de perturbaciones: el adaptador puede generar respuestas de ejemplo con formato estructurado, siempre que se validen manualmente dado el riesgo de error del 40,6% en validación.

## Benchmarks y rendimiento

Resultados del benchmark interno de teoría de perturbaciones de energía (verificador matemático independiente; respuestas malformadas o truncadas puntúan cero; dos muestras pareadas por problema; decodificación reservada):

| Panel | Este adaptador (GRPO semilla 1) | Base congelado | Diferencia [IC 95%] |
|---|---:|---:|---:|
| Comparación inicial | 47/64 (73,4%) | 31/64 (48,4%) | +25,00 [+10,94, +39,06] |
| Validación preespecificada | 152/256 (59,4%) | 132/256 (51,6%) | +7,81 [−0,78, +16,02] |
| Seguimiento exploratorio | 159/256 (62,1%) | 124/256 (48,4%) | +13,67 [+5,47, +21,88] |
| Controles de seis políticas | 156/256 (60,9%) | 133/256 (52,0%) | +8,98 [+0,39, +17,58] |

Datos adicionales de control: en el panel de controles, recompensar solo el formato dio 154/256; el adaptador lideró por 0,78 puntos (IC 95% de −7,42 a +8,98), por lo que el beneficio añadido de las etiquetas correctas es incierto. Una segunda semilla de GRPO obtuvo 148/256 en el seguimiento y 141/256 en el panel de controles. La validación del mismo checkpoint en problemas nuevos no superó el requisito de que el límite inferior del intervalo excediera cero; los dos paneles posteriores fueron exploratorios.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor probó en una única RTX A6000 de 48 GB con el base en BF16 y el adaptador en FP32. No se publican requisitos mínimos ni estimaciones para cuantizaciones del base.
- GPU recomendadas: RTX A6000 de 48 GB (configuración probada). No se han publicado pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: no disponible en la información proporcionada; el base Qwen3-14B en BF16 supera la VRAM de GPU de consumo habituales, y no se documenta una ruta cuantizada para el adaptador.
- Opciones de despliegue: script propio de inferencia con PEFT y PyTorch 2.9.1+cu128; el autor no documenta vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. El presupuesto de decodificación es de 3.072 tokens totales (2.816 iniciales más hasta 254 de respuesta en modo reservado).
- Entorno: Python 3.13, huggingface_hub 0.36.2, CUDA; el base se descarga automáticamente en el primer uso o se puede apuntar a una copia local con `--base-snapshot`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-CMT-RLAIF (este adaptador) | 14B base + LoRA rango 8 | No disponible (presupuesto de 3.072 tokens en evaluación) | 59,4% exacto en validación preespecificada | Apache-2.0 | Hugging Face, PEFT |
| Qwen/Qwen3-14B (base congelado) | 14B | No disponible en la información proporcionada | 51,6% exacto en el mismo panel | Apache-2.0 | Hugging Face |
| Adaptadores RLAIF/GRPO de dominio similares | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas publicadas frente a otros adaptadores especializados en teoría de perturbaciones ni frente a modelos de razonamiento matemático generalistas en este benchmark concreto.

## Limitaciones y advertencias

- La ganancia sobre el base en el panel de validación preespecificado (+7,81 puntos) tiene un intervalo de confianza al 95% que incluye cero (−0,78 a +16,02); la mejora no está establecida de forma concluyente.
- En el panel de controles, recompensar solo el formato alcanzó 154/256 frente a 156/256 del adaptador; el beneficio atribuible a las etiquetas correctas es incierto (diferencia de 0,78 puntos, IC de −7,42 a +8,98).
- La segunda semilla de GRPO rindió peor (148/256 en seguimiento, 141/256 en controles), lo que indica sensibilidad a la semilla.
- Sin reserva de respuesta, todas las respuestas del adaptador y del base alcanzaron el límite de 3.072 tokens; el modo `direct` incluido es solo una comprobación de carga y no reproduce la configuración reportada.
- El benchmark usó problemas JSON estructurados y formato estricto; el propio autor advierte de que los resultados en prompts de formato libre pueden diferir.
- Tasa de error del 40,6% en validación: no es apto para uso autónomo sin verificación matemática posterior.
- Riesgo de alucinación en coeficientes racionales fuera de la distribución de entrenamiento (48 problemas, 12 actualizaciones); el entrenamiento es muy corto y el dominio muy estrecho.
- Sesgos y comportamiento multilingüe: no disponibles; no se evaluaron.
- Licencia Apache-2.0 en el adaptador; el uso comercial está permitido, pero el modelo base Qwen3-14B tiene su propia licencia que debe verificarse por separado.
- El adaptador depende de un commit concreto del base (`40c069824f4251a91eefaf281ebe4c544efd3e18`); usar otra revisión puede alterar los resultados.
- No se documentan requisitos de hardware fuera de una RTX A6000 de 48 GB ni rutas de despliegue en servidores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLAIF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B/tree/40c069824f4251a91eefaf281ebe4c544efd3e18
- Revisión fijada del adaptador: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLAIF/tree/bbb78bc8a167dec51cf1d9d6144c336babc9809a
- Script de inferencia: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLAIF/blob/bbb78bc8a167dec51cf1d9d6144c336babc9809a/inference.py
- Prompt de ejemplo y semillas: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLAIF/blob/bbb78bc8a167dec51cf1d9d6144c336babc9809a/fixture.json
- Versiones de entorno: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLAIF/blob/bbb78bc8a167dec51cf1d9d6144c336babc9809a/requirements.txt
- Código de entrenamiento: https://github.com/RenormalizationTech/RL_LLM/blob/ba07689246a51ea23f76156b790b1bf2283e0160/tools/rlaif/p1_online.py
- Controles de formato y barajado: https://renormalizationtech.github.io/RL_LLM/rlaif.html#format-and-shuffle-controls
