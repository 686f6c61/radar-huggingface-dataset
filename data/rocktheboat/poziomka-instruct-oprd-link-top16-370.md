# RockTheBoat/poziomka-instruct-OPRD-Link-Top16-370

## Resumen

Poziomka Instruct OPRD-Link Top16-370 es un checkpoint experimental de un modelo MoE en polaco publicado por RockTheBoat, derivado por ajuste fino de cpral/poziomka_instruct_eksperyment_bieg15_5214. El modelo se ha entrenado con una tecnica de destilacion de conocimiento denominada OPRD-Link, que combina alineamiento de estados ocultos y de cambios residuales con destilacion por politica a nivel de token (OPD) sobre las 16 probabilidades principales del estudiante. La arquitectura declarada es `bailing_moe`, con 4.119.797.632 parametros totales segun los metadatos del Hub y un tamano de repositorio de 8,2 GB en BF16 con routers en FP32.

El modelo es relevante como pieza de investigacion sobre destilacion en modelos MoE: la model card documenta el impacto de 370 pasos de entrenamiento sobre la calidad conversacional medida con MT-Bench en polaco, asi como diagnosticos de entrenamiento detallados (loss, distancias de representacion, KL top-16, NLL del estudiante y del profesor). En MT-Bench PL obtuvo una puntuacion media de 2,13 frente a 2,25 del modelo de partida Run15, con mejoras en roleplay y humanidades pero caidas marcadas en matematicas y codigo. No es un modelo orientado a produccion, sino un checkpoint intermedio con fines experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (`bailing_moe`, codigo personalizado requerido en inferencia) |
| Parametros totales | 4.119.797.632 |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (limite de secuencia declarado en entrenamiento) |
| Tipos de cuantizacion | no disponible (se exporta en BF16 con routers en FP32) |
| Idiomas soportados | polaco (pl) |
| Licencia | no disponible |
| Formato de pesos | safetensors con `custom_code` |

## Arquitectura y entrenamiento

Se trata de un modelo de mezcla de expertos basado en la implementacion `bailing_moe`, con routers congelados durante el ajuste y exportado en BF16 con routers en FP32. La inferencia requiere el codigo Bailing incluido en el repositorio, por lo que es necesario revisar dicho codigo antes de habilitar `trust_remote_code` y fijar una revision concreta.

El entrenamiento se realizo con el framework OPRD-Link y tuvo como profesor a Instruktor Lotnictwa 7B 2. Durante el proceso el estudiante genero 94.720 respuestas (14.307.870 tokens de respuesta). La optimizacion uso AdamW con LR pico de 1e-5, 11 pasos de warmup, schedule constante tras el warmup y batch global de 256; longitud maxima de respuesta de 256 tokens y limite de secuencia de 2048. La perdida combina alineamiento de estados ocultos (peso 0,5), alineamiento de cambios residuales (peso 0,5), coeficiente log-norm de 0,1 y KL inversa conjunta sobre el top 16 renormalizado del estudiante con coeficiente 1. El adaptador geometrico permanecio congelado y solo se entrenaron la normalizacion final y la cabeza de salida.

## Capacidades

- Generacion de texto y conversacion multi-turno en polaco (97 % de turnos en polaco en la evaluacion MT-Bench PL, sin turnos vacios).
- Responder a tareas de razonamiento, matematicas y codigo, aunque con rendimiento bajo segun MT-Bench PL (1,83 en razonamiento, 0,81 en matematicas y 0,43 en codigo).
- Buen rendimiento relativo en roleplay (3,90) y humanidades (3,53) segun la misma evaluacion.
- No se documenta soporte de tool calling, function calling, uso de agentes, vision, audio ni modo razonamiento explicito.
- Capacidad multilingue limitada al polaco segun la metadata del modelo.

## Casos de uso

- Investigacion en destilacion de modelos MoE: replicar el pipeline OPRD-Link para comparar alineamiento de estados ocultos frente a destilacion clasica de logits en arquitecturas `bailing_moe`.
- Analisis de calidad conversacional en polaco: emplear el checkpoint como referencia intermedia en estudios sobre degradacion de matematicas y codigo durante la destilacion.
- Evaluacion de alineacion distribucional: usar las metricas K1 y K3 frente al profesor para validar implementaciones de KL inversa top-16.
- Prototipado de chatbots conversacionales en polaco para tareas de roleplay y humanidades, donde el modelo obtiene sus mejores puntuaciones (3,90 y 3,53).
- Generacion de respuestas breves en polaco con limite de 256 tokens, util para tareas de resumen o respuesta directa en entornos controlados de investigacion.
- Banco de pruebas de integracion con `trust_remote_code` y kernels personalizados: validar el despliegue de arquitecturas MoE con codigo remoto en pipelines de inferencia.

## Benchmarks y rendimiento

Evaluacion MT-Bench en polaco (Lodyga), media de tres ejecuciones (2,04, 2,11, 2,23):

| Modelo | Overall | Turn 1 | Turn 2 | Reasoning | Math | Code | Roleplay | Humanities |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Run15 | 2,25 | 2,46 | 2,03 | 2,05 | 1,72 | 0,95 | 3,52 | 3,20 |
| Link + Top-16 | 2,13 | 2,45 | 1,80 | 1,83 | 0,81 | 0,43 | 3,90 | 3,53 |

Diagnosticos de entrenamiento (primeros 5 pasos frente a ultimos 5):

| Metrica | Primeros 5 | Ultimos 5 | Cambio |
|---|---:|---:|---:|
| loss | 1,63775 | 1,41098 | -0,22677 |
| hidden_global_distance | 0,32823 | 0,29429 | -0,03394 |
| hidden_channel_distance | 0,40884 | 0,37915 | -0,02969 |
| hidden_norm_error | 0,09127 | 0,07727 | -0,01400 |
| delta_global_distance | 0,59880 | 0,56188 | -0,03692 |
| delta_channel_distance | 0,66468 | 0,63312 | -0,03156 |
| delta_norm_error | 0,22302 | 0,17847 | -0,04455 |
| top16_kl | 0,62177 | 0,46397 | -0,15779 |
| student_nll | 0,87897 | 0,45143 | -0,42754 |
| teacher_nll | 1,54665 | 0,94010 | -0,60655 |
| grad_norm | 1,22966 | 0,51552 | -0,71414 |
| kl_k1 | 0,66811 | 0,48908 | -0,17903 |

Evaluacion sobre respuestas muestreadas (paso 0 frente a paso 370):

| Paso | K1 | K3 | KL por secuencia | Tokens medios | Limite alcanzado |
|---:|---:|---:|---:|---:|---:|
| 0 | 0,6589 | 0,6479 | 94,24 | 143,0 | 25,1 % |
| 370 | 0,5147 | 0,4943 | 73,74 | 143,3 | 28,6 % |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Con 4,12 mil millones de parametros en BF16 (8,2 GB de pesos), se puede estimar aproximadamente 8-9 GB solo para pesos en BF16, y alrededor de 2-3 GB en cuantizacion de 4 bits, mas el overhead de KV cache para contexto de 2048 tokens.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, GPUs de 16 GB o mas en BF16 y GPUs consumer de 8-12 GB con cuantizacion.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. La inferencia requiere el codigo `bailing_moe` incluido con `custom_code` y `trust_remote_code`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPRD-Link Top16-370 | 4,12 B totales | 2048 | MT-Bench PL 2,13 | no disponible | Hugging Face |
| Run15 (modelo de partida) | no disponible | no disponible | MT-Bench PL 2,25 | no disponible | Hugging Face |
| Instruktor Lotnictwa 7B 2 (profesor) | ~7 B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un checkpoint experimental de investigacion; no esta pensado para uso en produccion.
- Requiere `custom_code` y `trust_remote_code`, lo que implica riesgo de ejecucion de codigo remoto; hay que revisar el codigo Bailing y fijar una revision.
- Licencia no especificada: no hay autorizacion explicita de uso comercial.
- Solo soporta polaco segun la metadata; el rendimiento en otros idiomas no esta documentado.
- Caida sustancial en matematicas (1,72 a 0,81) y codigo (0,95 a 0,43) respecto a Run15, con descenso general de 2,25 a 2,13.
- Ventana de contexto limitada a 2048 tokens, insuficiente para conversaciones largas o documentos extensos.
- El 28,6 % de las respuestas muestreadas alcanzo el limite de longitud a 256 tokens, lo que puede truncar salidas complejas.
- Riesgo de alucinacion inherente a un modelo destilado con calidad conversacional baja; no hay datos de evaluacion de seguridad ni de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link-Top16-370
- Modelo base: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
- Profesor: https://huggingface.co/cpral/instruktor-lotnictwa-7B-2-hf
- OPRD-Link: https://github.com/adamo1139/OPRD-Link
- Leaderboard Łodyga / MT-Bench PL: https://github.com/adamo1139/lodyga/blob/master/leaderboard.md
