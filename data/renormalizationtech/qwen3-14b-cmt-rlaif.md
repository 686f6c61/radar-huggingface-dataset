# RenormalizationTech/Qwen3-14B-CMT-RLAIF

## Resumen

Qwen3-14B-CMT-RLAIF es un adaptador LoRA de tipo PEFT entrenado mediante aprendizaje por refuerzo a partir de retroalimentacion de IA (RLAIF) con GRPO sobre el modelo base Qwen/Qwen3-14B. Lo desarrolla el usuario RenormalizationTech y su objetivo es muy concreto: predecir coeficientes de energia exactos hasta segundo orden en teoria de perturbaciones no degenerada, devolviendo la respuesta en un bloque JSON estructurado.

El adaptador se aplica sobre las proyecciones query, key, value y output de la atencion del modelo base, con rango 8, alpha 16 y dropout 0. El entrenamiento utilizo 48 problemas durante 12 actualizaciones de GRPO, con dos profesores de IA locales (gemma4:31b y qwen3.8:27b-q4_K_M) que acordaron 96 de 106 claves de respuesta candidatas, todas verificadas de forma independiente.

Su relevancia es metodologica mas que de proposito general: documenta con detalle un flujo RLAIF con verificacion matematica exacta, controles de formato y evaluacion estadistica con intervalos bootstrap pareados. El resultado principal es un 59,4% de exactitud en el panel de validacion preespecificado frente al 51,6% del modelo base, aunque el intervalo de confianza del 95% incluye cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-14B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (el adaptador es LoRA de rango 8; el base tiene 14B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; el script de inferencia usa un presupuesto de 3.072 tokens |
| Tipos de cuantizacion | No disponible (inferencia de referencia en BF16 para el base y FP32 para los pesos LoRA) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-14B (revision fijada 40c069824f4251a91eefaf281ebe4c544efd3e18) y modifica exclusivamente las proyecciones de atencion query, key, value y output. Los pesos LoRA tienen rango 8, alpha 16 y dropout 0, y se aplican en FP32 sobre el base congelado en BF16. El modelo base es un transformer decoder-only denso de 14.000 millones de parametros.

El entrenamiento es un RLAIF con GRPO: dos profesores locales de Ollama (gemma4:31b y qwen3.8:27b-q4_K_M) seleccionaron problemas en los que coincidian sus respuestas (96 de 106 candidatos), y un verificador independiente calculo los coeficientes exactos y exigio coincidencia con cada clave acordada. Se usaron 48 problemas durante 12 actualizaciones de GRPO, con cuatro respuestas muestreadas por problema (temperatura 0,6, top-k 20, top-p 0,95). La recompensa era binaria: 1 solo si la respuesta terminaba con un bloque final valido que contuviera los tres coeficientes correctos antes del limite de tokens. Las recompensas se estandarizaron dentro de cada grupo de cuatro, con objetivo recortado, probabilidades renormalizadas tras el filtrado top-k/top-p, AdamW con tasa de aprendizaje 0,0001, recorte de la razon de politica en 0,2 y penalizacion KL. El texto de la model card se corta en ese punto, por lo que el coeficiente KL no esta disponible.

Una innovacion operativa destacable es la decodificacion "reserved": se permiten 2.816 tokens iniciales y, si el bloque de razonamiento sigue abierto en esa frontera, el decodificador inserta dos tokens de cierre y reserva hasta 254 tokens para la respuesta, con un presupuesto total de 3.072 tokens.

## Capacidades

- Generacion de texto especializada en fisica matematica: calculo de coeficientes de energia exactos hasta segundo orden en teoria de perturbaciones no degenerada.
- Salida estructurada en JSON estricto dentro de un bloque final con etiquetas de cierre del tipo final.
- Razonamiento de varios pasos con modo de pensamiento del modelo base Qwen3, controlado mediante la decodificacion reservada.
- Capacidad de seguir instrucciones con formato de respuesta fijado (tres coeficientes racionales).
- Hereda del base Qwen3-14B las capacidades generales de generacion de texto, codigo y matematicas, aunque el adaptador no fue entrenado para ellas.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio especifico para este adaptador.

## Casos de uso

- Calculo asistido de coeficientes perturbativos: el adaptador recibe energias no perturbadas, matriz de perturbacion e indice objetivo en JSON y devuelve los tres coeficientes racionales exactos, lo que permite integrarlo en un pipeline de verificacion simbolica.
- Generacion de problemas de fisica cuantica con solucion verificable: sirve como generador de ejercicios cuyo resultado puede comprobarse de forma automatica por un verificador independiente.
- Investigacion en RLAIF y GRPO: el repositorio documenta el flujo completo (profesores, verificador, recompensas, controles de formato y shuffle), lo que lo convierte en una referencia reproducible para experimentos de alineacion.
- Evaluacion de decodificacion con presupuesto de tokens: el modo reservado permite estudiar el efecto de forzar el cierre del razonamiento antes de responder en modelos con modo de pensamiento.
- Prototipado de agentes de razonamiento matematico con salida JSON estricta: la recompensa binaria por formato valido garantiza respuestas parseables, util para integraciones que consumen JSON.
- Analisis de controles de recompensa: los paneles de control (recompensa solo de formato, recompensas barajadas) permiten auditar cuanto aporta la senal de correccion frente al formato.

## Benchmarks y rendimiento

Los datos provienen de un benchmark interno de perturbacion de energia con verificador matematico independiente; las respuestas mal formadas o truncadas puntuan cero. Cada fila usa problemas nuevos, dos muestras pareadas por problema y decodificacion reservada.

| Panel | Adaptador (GRPO semilla 1) | Base congelado | Diferencia [IC 95%] |
|---|---:|---:|---:|
| Comparacion inicial | 47/64 (73,4%) | 31/64 (48,4%) | +25,00 [+10,94, +39,06] |
| Validacion preespecificada | 152/256 (59,4%) | 132/256 (51,6%) | +7,81 [-0,78, +16,02] |
| Seguimiento exploratorio | 159/256 (62,1%) | 124/256 (48,4%) | +13,67 [+5,47, +21,88] |
| Controles de seis politicas | 156/256 (60,9%) | 133/256 (52,0%) | +8,98 [+0,39, +17,58] |

Datos adicionales: en el panel de controles, recompensar solo el formato dio 154/256, de modo que el adaptador lidera por 0,78 puntos (IC 95% de -7,42 a +8,98). Una segunda semilla de GRPO obtuvo 148/256 en el seguimiento y 141/256 en controles. En una comprobacion sin reserva de respuesta, las 256 respuestas del adaptador y las 256 del base agotaron el limite de 3.072 tokens.

## Requisitos de hardware

- VRAM estimada: el base de 14B en BF16 requiere aproximadamente 28 GB solo para pesos, mas memoria para KV cache y activaciones; con cuantizacion de 4 bits el base baja a unos 8-9 GB, aunque el adaptador se aplica en FP32.
- GPU recomendadas: el autor probo en una unica RTX A6000 de 48 GB; tambien son adecuadas A100 40/80 GB, H100 y L40S.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en BF16; podria caber en una RTX 4090 o similar solo con cuantizacion del base, algo no documentado por el autor.
- Despliegue: el bundle incluye un script de inferencia propio con PyTorch 2.9.1+cu128 y huggingface_hub 0.36.2; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Presupuesto de generacion: 3.072 tokens totales, con 2.816 iniciales y hasta 254 reservados para la respuesta en modo reserved.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-CMT-RLAIF (este) | 14B + LoRA rango 8 | No disponible | 59,4% en validacion preespecificada | Apache-2.0 | Hugging Face (40 descargas) |
| Qwen/Qwen3-14B (base) | 14B | No disponible | 51,6% en validacion preespecificada | Apache-2.0 | Hugging Face |
| Adaptador con recompensa solo de formato (control) | 14B + LoRA | No disponible | 154/256 (60,2%) en controles | No disponible | No disponible |

No se dispone de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La ganancia en el panel de validacion preespecificado no es concluyente: el intervalo de confianza del 95% de la diferencia incluye cero.
- El beneficio atribuible a las etiquetas correctas frente a la recompensa de formato es incierto: en controles, la diferencia es de 0,78 puntos con intervalo de -7,42 a +8,98.
- Los paneles de seguimiento y de controles son exploratorios, no confirmatorios.
- Sin la reserva de respuesta, todas las generaciones alcanzaron el limite de 3.072 tokens, lo que indica una tendencia fuerte a agotar el presupuesto.
- El benchmark se basa en problemas JSON estructurados y formato estricto con etiquetas final; el rendimiento en prompts de texto libre puede diferir.
- El adaptador esta especializado exclusivamente en teoria de perturbaciones: no debe esperarse mejora general en otras tareas respecto al base.
- La model card no documenta sesgos, idiomas soportados ni comportamiento multilingue.
- El repositorio ocupa 0,0 GB segun Hugging Face, coherente con un adaptador LoRA pequeno; no incluye los pesos del base, que deben descargarse aparte.
- El texto de la model card esta truncado en la descripcion de hiperparametros de entrenamiento (coeficiente KL no disponible).

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLAIF
- Revision fijada del adaptador: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLAIF/tree/bbb78bc8a167dec51cf1d9d6144c336babc9809a
- Modelo base Qwen3-14B (revision fijada): https://huggingface.co/Qwen/Qwen3-14B/tree/40c069824f4251a91eefaf281ebe4c544efd3e18
- Prompt de ejemplo y semillas: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLAIF/blob/bbb78bc8a167dec51cf1d9d6144c336babc9809a/fixture.json
- Codigo de inferencia: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLAIF/blob/bbb78bc8a167dec51cf1d9d6144c336babc9809a/inference.py
- Versiones de entorno: https://huggingface.co/RenormalizationTech/Qwen3-14B-CMT-RLAIF/blob/bbb78bc8a167dec51cf1d9d6144c336babc9809a/requirements.txt
- Codigo de entrenamiento: https://github.com/RenormalizationTech/RL_LLM/blob/ba07689246a51ea23f76156b790b1bf2283e0160/tools/rlaif/p1_online.py
- Controles de formato y shuffle: https://renormalizationtech.github.io/RL_LLM/rlaif.html#format-and-shuffle-controls
