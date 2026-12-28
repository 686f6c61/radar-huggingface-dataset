# porkr/Muse-Glimmer-1.5-30B-Unbound-NVFP4-assistant

## Resumen

Muse-Glimmer-1.5-30B-Unbound-NVFP4-assistant es un drafter especulativo DFlash-2 de 5 capas, cuantizado en 4 bits NVFP4 (W4A16) y destilado con QAT, que el usuario porkr publica en Hugging Face como complemento para el modelo objetivo `nokeepai/Muse-Glimmer-1.5-30B-Unbound` (una edición sin rechazos del modelo de 30.000 millones de parámetros de Meta). Su propósito no es generar texto de forma autónoma, sino acelerar la decodificación especulativa sin pérdida del modelo objetivo en GPUs NVIDIA Blackwell (sm_121a GB10 y sm_120a).

El checkpoint ocupa 1,84 GiB y se apoya en un drafter base BF16 de 5 capas de `meta-models/Muse-Glimmer-1.5-30B-assistant`, que originalmente pesaba 5,54 GB. La adaptación al modelo objetivo se realizó con dos etapas: cuantización QAT NVFP4 de la columna vertebral y refinamiento en BF16 de los libros de códigos bilineales del `CandidateSelector`. Se entrenó sobre 619.887 tokens del profesor Unbound-FP8 en una única estación GB10.

Su relevancia es práctica: cuando un modelo objetivo sufre edición de alineamiento, las representaciones ocultas en las capas de captura del drafter se desplazan y la tasa de aceptación cae. Este drafter recupera ese alineamiento manteniendo una verificación estrictamente sin pérdida, de modo que el peor caso es una menor velocidad, nunca una menor calidad de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo DFlash-2: columna vertebral transformer de 5 capas con bloques paralelos, adaptador de características de 5 capturas (`fc` [6656, 33280]), convoluciones de atención y MLP agrupadas de 2 capturas, y un `CandidateSelector` bilineal con libros de códigos |
| Parametros totales | Aproximadamente 2.668 millones en el drafter (2.334,4M columna vertebral NVFP4 + 221,5M `fc` + 112,8M módulos BF16/FP8); el tamaño se probabiliza en el título del modelo (30B), no en los pesos del repo |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (`W4A16_NVFP4`: `E2M1`, grupo 16 con `F8_E4M3`, `weight_scale_2` en tensor F32) en la columna vertebral y en `fc`; BF16/FP8 en normas y módulos de alta precisión; libros de códigos del selector en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0, con atribución obligatoria en `NOTICE` a nokeep (nokeep.ai) y Meta Platforms, Inc. |
| Formato de pesos | safetensors (librería `safetensors`, exportación NVFP4 con ModelOpt, etiqueta `8-bit`) |

Capacidad nominal del vocabulario del profesor: 202.048 tokens. Peso del repositorio: 1,9 GB. Descargas y likes en el momento de la consulta: 0.

## Arquitectura y entrenamiento

El drafter es un bloque paralelo de 5 capas que captura representaciones en las capas L1, L13, L25, L37 y L49 del modelo objetivo. Un adaptador `fc` de dimensión 6656 a 33280 alimenta un conjunto de módulos de alta precisión (RMSNorm, convoluciones de atención `attention_conv` y `mlp_conv` de 2 capturas) más una columna vertebral transformer NVFP4 de 2.334,4M de parámetros. La selección de candidatos a múltiples pasos se hace mediante un selector bilineal: `score(c | prev, h_s) = unary_16[c] + <succ_cb[c], pred_cb[prev] * g_proj(h_s)>`, con libros de códigos de forma [202048, 256] en BF16.

El entrenamiento se dividió en dos etapas sobre 619.887 tokens del profesor Unbound-FP8, repartidos en 14 fragmentos en streaming de 3,2 GB y un conjunto de validación estratificado de 15.401 tokens. Los datos mezclan despliegues especulativos on-policy (uso de herramientas agéntico, depuración multiturno, razonamiento de seguridad y AppSec, STEM y matemáticas) con ventanas reales de código de sistemas en C++, CUDA, Python y Rust.

La etapa 2 aplicó QAT NVFP4 de la columna vertebral (1.087 pasos, 3 épocas) con tasas de aprendizaje diferenciadas por precisión: 1,5e-5 en módulos BF16/FP8 (112,8M parámetros), 2,0e-6 en `fc` (221,5M) y 8,0e-7 en la columna vertebral (2.334,4M), con EMA FP32 de decaimiento 0,985 y `weight_scale_2` compartido entre `(q_proj, k_proj, v_proj)` y entre `(gate_proj, up_proj)` dentro del STE. La función de pérdida minimiza directamente la tasa de aceptación TV especulativa `1 - sum_{c en Top16} min(p_top64_topp95(c), q_selector(c))` junto con una KL de recuerdo unario Top-96 que preserva la escala (`unary_temp = 1,66`).

La etapa 2b refinó en BF16 puro los libros de códigos del `CandidateSelector` (725 pasos, 361 segundos). El autor documenta tres patologías resueltas: oscilación de umbral E2M1 con pasos AdamW de 1,5e-5 (Nagel et al., ICML 2022), aplanamiento de la cola por el logit-softcap `20 * tanh(raw * mult / 20)` del profesor frente al head sin softcap del drafter, y el cuello de botella de unos libros de códigos congelados. La derivación de optimalidad presentada en la model card establece que, con masa capturada `M_16 = sum_{c=1}^{16} p_c <= 1`, la asignación `q*_c = p_c / M_16` cumple `q*_c >= p_c` para todo candidato y alcanza el límite superior exacto `alpha(q*) = sum_{c=1}^{16} min(p_c, q*_c) = M_16`, coincidiendo con el `argmax` voraz a T=0.

## Capacidades

- Decodificación especulativa de árbol DFlash-2 alineada al modelo objetivo `nokeepai/Muse-Glimmer-1.5-30B-Unbound` (Block-128 FP8 / BF16), con verificación por muestreo por rechazo estrictamente sin pérdida.
- No es un modelo generativo autónomo: su salida es una propuesta de tokens y un ranking de candidatos unarios de tamaño Top-16 que el verificador del modelo objetivo acepta o descarta.
- Aceleración pensada para flujos agénticos: llamadas a herramientas, ediciones de código multiturno y análisis de seguridad y sistemas en modo de razonamiento profundo (`xhigh`, con etiquetas think).
- Soporte de vocabulario de 202.048 tokens en el selector bilineal y en la cabeza unaria.
- Ejecución en GPUs NVIDIA Blackwell (sm_121a GB10 y sm_120a) mediante pesos y escalas NVFP4.
- No se documentan capacidades de visión, audio ni multilingüismo propio.

## Casos de uso

- Aceleración de agentes de programación: el drafter se empareja con `Muse-Glimmer-1.5-30B-Unbound` para proponer árboles de continuación en ediciones de código multiturno, donde el entrenamiento incluyó ventanas reales de C++, CUDA, Python y Rust; la verificación por rechazo garantiza que la distribución del objetivo no se altera.
- Atención al cliente automatizada sobre el modelo objetivo: al reducirse el coste por token generado, el modelo de 30B resulta viable en despliegues con concurrencia alta, siempre que la ventana de contexto del objetivo sea suficiente (la longitud de contexto del drafter no está documentada).
- Pipelines de análisis de seguridad y AppSec: el profesor fue entrenado con despliegues on-policy de razonamiento de seguridad; el drafter acelera respuestas largas en modo de razonamiento profundo manteniendo la exactitud del verificador.
- Red-teaming y alineamiento: la model card declara que el modelo objetivo reduce sustancialmente los comportamientos de rechazo y está pensado para investigación de seguridad de la IA, alineamiento y red-teaming; el drafter acelera la generación de trayectorias de sondeo en esos experimentos.
- Investigación en decodificación especulativa: el repositorio de código reproducible (ishtihoss/unbound-dflash2-qat) permite validar el efecto de la cuantización NVFP4 y del refinamiento de libros de códigos sobre la tasa de aceptación y los tok/s en una sola GB10.
- Evaluación de infraestructura Blackwell: útil para medir el rendimiento de NVFP4 con ModelOpt sobre sm_121a/sm_120a antes de comprometer un despliegue productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe mecánicas de entrenamiento (pérdida de aceptación TV, recuerdo unario Top-96, número de pasos y épocas), pero no incluye tablas con MMLU, HumanEval, GSM8K ni tasas de aceptación medidas.

## Requisitos de hardware

- VRAM del drafter: 1,84 GiB en NVFP4 según la model card y 1,9 GB de tamaño de repositorio; la huella en inferencia incluye además los libros de códigos BF16 de [202048, 256] y las activaciones, no cuantificadas en la información disponible.
- No cabe por sí solo como sustituto: requiere ejecutar el modelo objetivo `nokeepai/Muse-Glimmer-1.5-30B-Unbound` (30.000 millones de parámetros, Block-128 FP8 / BF16) en GPU acompañante o en la misma GPU, con la VRAM correspondiente que no se detalla en la fuente.
- GPUs recomendadas y compatibilidad: NVIDIA Blackwell (`sm_121a` GB10 / DGX Spark y `sm_120a`); no se documenta soporte para A100, H100 ni RTX 4090, ya que las escalas NVFP4 están orientadas a Blackwell.
- Opciones de despliegue: safetensors con exportación NVFP4 de ModelOpt; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor menciona entrenamiento y validación en 1× GB10, pero no publica cifras de tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| porkr/Muse-Glimmer-1.5-30B-Unbound-NVFP4-assistant | ~2.668M (drafter) | No disponible | Drafter DFlash-2 para Unbound | NVFP4 W4A16 + BF16 en libros de códigos | Apache 2.0 | Hugging Face (0 descargas) |
| meta-models/Muse-Glimmer-1.5-30B-assistant | ~5,54 GB en BF16 (drafter de 5 capas) | No disponible | Drafter base alineado a Meta | BF16 | No disponible en la fuente | Hugging Face |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | 30B | No disponible | Modelo objetivo sin rechazos | Block-128 FP8 / BF16 | No disponible en la fuente | Hugging Face |
| Muse-Glimmer-1.5-30B (base de Meta) | 30B | No disponible | Modelo generativo general | No disponible | No disponible en la fuente | No disponible |

Alternativas equivalentes de otros proveedores no disponibles en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de uso general: sin el modelo objetivo emparejado no produce texto utilizable. La calidad de salida depende íntegramente de `nokeepai/Muse-Glimmer-1.5-30B-Unbound`.
- Cuantización de bajo ancho de banda: NVFP4 E2M1 solo tiene 8 niveles no negativos; el autor documenta que incluso con QAT hay sensibilidad a la tasa de aprendizaje y riesgo de colapso de la tasa de aceptación si se reentrena sin las recetas descritas.
- Alineamiento reducido en el objetivo: la model card advierte explícitamente de que el modelo objetivo ha visto sustancialmente reducidos sus comportamientos de rechazo y puede generar contenido sobre temas sensibles, adversarios o restringidos sin negarse. Está declarado solo para investigación de seguridad, red-teaming y alineamiento.
- Uso comercial: la licencia es Apache 2.0, pero exige conservar `NOTICE` y la atribución a nokeep y Meta Platforms; cualquier uso comercial debe verificar también la licencia del modelo base de Meta.
- Longitud de contexto e idiomas no documentados; no se puede asumir una ventana concreta ni un conjunto de idiomas para el drafter.
- Dependencia de hardware: las escalas NVFP4 y el formato de exportación están orientados a Blackwell; ejecutar en otras arquitecturas puede requerir reconversión y no está previsto en la información disponible.
- Repositorio con muy baja adopción (0 descargas, 0 likes en el momento de la consulta); validar antes de usarlo en producción.
- La tarjeta de modelo está redactada en inglés y corta su contenido en la sección de optimalidad; puede haber datos adicionales no visibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/porkr/Muse-Glimmer-1.5-30B-Unbound-NVFP4-assistant
- Modelo objetivo: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Checkpoint base del drafter: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Código de entrenamiento, exportador NVFP4 STE y benchmarks reproducibles: https://github.com/ishtihoss/unbound-dflash2-qat
- nokeep labs: https://nokeep.ai
- Paper citado sobre redondeo en cuantización: Nagel et al., ICML 2022 (no se proporciona URL en la información disponible)
