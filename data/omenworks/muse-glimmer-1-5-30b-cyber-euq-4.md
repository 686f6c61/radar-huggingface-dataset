# OmenWorks/Muse-Glimmer-1.5-30B-Cyber-EUQ-4

## Resumen

Muse-Glimmer-1.5-30B-Cyber-EUQ-4 es una cuantizacion nativa en formato Eureka Quant (EUQ v2.1, contenedor `.eukc v1`, perfil `EUQ-4`) del modelo sergiogmn/Muse-Glimmer-1.5-30B-Cyber, un modelo multimodal de tipo image-text-to-text de 30.000 millones de parametros orientado a ciberseguridad y red-teaming. La publica el usuario OmenWorks y la calibra con estadisticas de activacion por canal en BF16 completo (fichero imatrix con 51.200 tokens).

El objetivo de esta version es reducir el peso del checkpoint hasta unos 15,05 GiB en GPU para el nucleo de texto (16,90 GiB con la vision opcional), de modo que quepa en GPU de 24 GiB como la RTX 3090 o la RTX 4090 con 9-10 GiB libres para la cache KV en contexto largo. Se distribuye bajo licencia Apache 2.0 y soporta ingles y castellano.

Su relevancia es practica: permite ejecutar localmente un VLM de 30B afinado para tareas ofensivas y defensivas de seguridad sin depender de una GPU de datacenter, aunque exige un runtime especifico (eureka-quant con `libeuq_cuda_rt.so`) en lugar de vLLM estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; el contenido de la model card no detalla el tipo de transformer) |
| Parametros totales | 26,51B en las 417 matrices cuantizadas del checkpoint (modelo base nominal de 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la card menciona solo la VRAM libre para cache KV, no la ventana maxima) |
| Tipos de cuantizacion | EUQ-4 (EUQ-iMix-LM4, 4,25 bpw, Block-FWHT-64 + iMix-CD) en 416 capas; lm_head en EUQ-Q8-SPLIT (8,25 bpw); embed_q8 INT8-G64; vision_q8 INT8-G64 opcional; normas en BF16 |
| Idiomas soportados | en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | `.eukc v1` (contenedor propio de Eureka Quant) + safetensors para acompanantes (embed_q8, escales de canal, tensores exentos, vision opcional); JSON de mapa de tensores |

## Arquitectura y entrenamiento

El checkpoint no entrena el modelo desde cero: cuantiza el base sergiogmn/Muse-Glimmer-1.5-30B-Cyber, un VLM afinado para ciberseguridad y red-teaming que, segun los tags, es una variante "abliterated" (sin las capas o direcciones de rechazo tipicas). Sobre ese base se aplica EUQ-4 con escalado por bloque (Block-FWHT-64) y un esquema iMix-CD que asigna precision distinta a los canales segun su sensibilidad, con el lm_head separado en Q8-SPLIT por su impacto en la salida.

La calibracion usa un fichero imatrix GGUF generado en BF16 completo con 51.200 tokens de activaciones reales por canal. El resultado reportado es una SQNR ponderada de 23,992 dB (22,017 dB sin ponderar), coseno medio de 0,99785 y SQNR minima de 21,624 dB. La verificacion con `euq-cli verify` pasa con CRC32C Castagnoli en 417/417 matrices y SHA-256 sobre los 1.324 tensores acompanantes. No se explicitan datos sobre el dataset del afinado ni sobre tecnicas de RLHF/DPO del modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con soporte de historial y contexto extenso.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), con vision cuantizada a INT8-G64 en un fichero opcional.
- Asistencia en ciberseguridad y red-teaming: analisis de vulnerabilidades, redaccion de pruebas, generacion de contenido ofensivo y defensivo sin filtros de rechazo (variante abliterated).
- Razonamiento y redaccion tecnica en ingles y castellano.
- Comprension de imagenes de pantalla, diagramas o capturas en flujos de analisis de seguridad.
- Atencion conversacional de varios turnos sin una ventana de contexto declarada; no consta soporte de tool calling ni de agentes.
- No consta modo de razonamiento extendido (thinking) ni otras capacidades especiales.

## Casos de uso

- Red-teaming local de aplicaciones propias: el modelo permite generar intentos de ataque y pruebas de borde contra un servicio de desarrollo sin enviar prompts sensibles a una API externa. Al estar cuantizado a 4,25 bpw, cabe en una GPU de 24 GiB.
- Formacion y laboratorios de seguridad: estudiantes e investigadores pueden lanzar sesiones de analisis de vulnerabilidades en portatil o workstation con CUDA, aprovechando la licencia Apache 2.0.
- Analisis de capturas y diagramas de red: el canal de vision permite subir una imagen (topologia, captura de traza, esquema de autenticacion) y obtener una descripcion acompanada de hipotesis de explotacion o mitigacion.
- Automatizacion de informes en castellano: el soporte en en/es permite redactar informes de auditoria y notas de hallazgos directamente en castellano, a partir de notas o logs pegados en el prompt.
- Evaluacion de politicas de moderacion: al ser una variante abliterated, permite medir hasta donde llegan los modelos filtrados frente a uno sin filtros y calibrar clasificadores de seguridad.
- Inferencia aislada en entornos con requisitos de soberania de datos: al no depender de servicios en la nube y usar licencia Apache 2.0, encaja en entornos de defensa o administraciones publicas donde los datos no pueden salir del perimetro.
- Prototipos de asistente de apoyo a analistas SOC: la ventana de texto + imagen posibilita flujos de triaje con el analista pegando indicadores y capturas, aunque la ventana de contexto no esta declarada y conviene validarla antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es la distorsion de cuantizacion: SQNR ponderada 23,992 dB, SQNR sin ponderar 22,017 dB, coseno medio 0,99785 y SQNR minima 21,624 dB. No constan puntuaciones en MMLU, HumanEval, GSM8K, CyberSecEval ni en el benchmark equivalente.

## Requisitos de hardware

- VRAM de inferencia: 15,05 GiB con todo en GPU para el nucleo de texto (`13,76 GiB` si `embed_q8` se deja en CPU); 16,90 GiB si se carga la vision (`optional_vision_q8.safetensors`, 1,85 GiB).
- GPU recomendadas: RTX 3090 o RTX 4090 de 24 GiB, donde segun el autor quedan 9-10 GiB de VRAM libre para cache KV en contexto largo. En GPU de 16 GiB cabe el nucleo de texto en el limite; hacen falta 24 GiB o mas para el VLM completo con holgura.
- No cabe en GPU de consumo de 8-12 GiB en esta cuantizacion.
- Despliegue: solo con el runtime nativo Eureka Quant (`eureka-quant`, `libeuq_cuda_rt.so`, `tools/euq_runtime.py`). El autor ofrece una variante NVFP4 de reemplazo directo para vLLM (`OmenWorks/Muse-Glimmer-1.5-30B-Cyber-EUQ-NVFP4-Stock`); llama.cpp, Ollama y TGI no estan soportados para el contenedor `.eukc`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| OmenWorks/Muse-Glimmer-1.5-30B-Cyber-EUQ-4 | 26,51B cuantizados (base 30B) | no disponible | EUQ-4 (4,25 bpw) + Q8-SPLIT lm_head | Apache 2.0 | eureka-quant nativo |
| sergiogmn/Muse-Glimmer-1.5-30B-Cyber (base) | 30B | no disponible | BF16 | no disponible | ecosistema Transformers |
| OmenWorks/Muse-Glimmer-1.5-30B-Cyber-EUQ-NVFP4-Stock | no disponible | no disponible | NVFP4 | Apache 2.0 (segun la card del autor) | vLLM (compressed-tensors) |
| Otros modelos de 30B en 4 bits (p.ej. Llama/Qwen) | no disponible | no disponible | no disponible | variable | no disponible |

La comparativa con modelos de referencia generales de 30B no puede completarse porque la informacion disponible no incluye sus especificaciones.

## Limitaciones y advertencias

- Es una variante abliterated: elimina los mecanismos de rechazo del modelo base, por lo que puede producir contenido ofensivo sin filtro alguno. No es apta para exposicion publica sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de 30B cuantizados a 4,25 bpw; la SQNR minima de 21,624 dB indica perdida no uniforme en las partes mas sensibles.
- La cuantizacion introduce distorsion frente al base BF16; los casos criticos de ciberseguridad exigen validacion manual.
- Idiomas limitados a ingles y castellano; no se declara el resto de lenguas.
- No consta la longitud de contexto soportada, lo que impide planificar despliegues con ventanas mayores sin medir antes.
- El formato `.eukc v1` ata la inferencia a un runtime propietario del autor (Eureka Quant) y complica la portabilidad; para vLLM hay que usar la variante NVFP4.
- El modelo esta pensado para uso legal y etico en pruebas autorizadas; su uso en ataques no consentidos queda fuera de las condiciones de la licencia Apache 2.0 solo en tanto el usuario no cumpla la legislacion aplicable.
- No hay datos de benchmarks publicados que permitan verificar la calidad tras la cuantizacion.

## Enlaces

- [Repositorio Hugging Face: OmenWorks/Muse-Glimmer-1.5-30B-Cyber-EUQ-4](https://huggingface.co/OmenWorks/Muse-Glimmer-1.5-30B-Cyber-EUQ-4)
- [Modelo base: sergiogmn/Muse-Glimmer-1.5-30B-Cyber](https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber)
- [Variante NVFP4 para vLLM: OmenWorks/Muse-Glimmer-1.5-30B-Cyber-EUQ-NVFP4-Stock](https://huggingface.co/OmenWorks/Muse-Glimmer-1.5-30B-Cyber-EUQ-NVFP4-Stock)
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
