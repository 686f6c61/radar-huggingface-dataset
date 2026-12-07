# sallani/ELISAR-Edge-TARA-Qwen3-1.7B

## Resumen

ELISAR-Edge-TARA-Qwen3-1.7B es un modelo de lenguaje pequeno (1.720.574.976 parametros) desarrollado por el usuario sallani y publicado en Hugging Face. Se trata de un ajuste fino (LoRA) sobre `huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2`, una version "abliterada" de Qwen3-1.7B que ha sido modificada para eliminar los mecanismos de rechazo. El modelo esta especializado en generar analisis de amenazas y evaluacion de riesgos (TARA) segun la norma ISO/SAE 21434 para sistemas automotrices, IoT e ICS.

El modelo resuelve un problema muy concreto: a partir de una descripcion libre de un sistema (una ECU de vehiculo, un dispositivo IoT, un componente industrial), produce un unico objeto JSON estructurado con activos, escenarios de dano, escenarios de amenaza STRIDE, rutas de ataque y tratamientos. El nivel de riesgo no lo genera el modelo, sino que lo calcula la aplicacion a partir de impacto x factibilidad usando la matriz del Anexo H de la norma. Esta disenado para ejecutarse en el borde (portatil, Mac o navegador via WebGPU), de modo que los datos del sistema analizado nunca abandonan la maquina.

Su relevancia actual radica en que demuestra que un modelo de 1.7B puede producir salidas JSON altamente estructuradas y validas para un dominio tecnico regulado, con un 95.6 % de esquema valido en un conjunto de prueba congelado, superando ampliamente a su modelo base en zero-shot. La licencia Apache 2.0 y la disponibilidad de formatos GGUF, MLX y ONNX facilitan su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, GGUF Q4_K_M, MLX 4-bit, ONNX q4f16 |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-1.7B, un transformer decoder-only, en su variante abliterada de huihui-ai. Sobre esta base se aplico un ajuste fino con LoRA orientado a la generacion de TARA conforme a ISO/SAE 21434. El entrenamiento utilizo datos sinteticos FR/EN sobre diversos arquetipos de sistemas, algunos de los cuales se reservaron como conjuntos de prueba (held-out) para evaluar la generalizacion. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset.

La innovacion principal reside en el formato de salida: el modelo genera un unico objeto JSON con un esquema estricto que incluye item, assets, damage_scenarios, threat_scenarios, attack_paths y treatments. El nivel de riesgo se delega a la aplicacion, que lo calcula con la matriz del Anexo H, evitando que el modelo invente valores de riesgo. La base abliterada permite tratar temas ofensivos sin rechazo, lo que resulta util en modelado de amenazas defensivo, aunque el ajuste fino mantiene las salidas a nivel de diseno (sin codigo de explotacion ni payloads). No se mencionan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de analisis TARA estructurado en JSON conforme a ISO/SAE 21434.
- Identificacion de activos y escenarios de dano con categoria e impacto.
- Generacion de escenarios de amenaza segun la taxonomia STRIDE.
- Descripcion de rutas de ataque con vector y factibilidad.
- Propuesta de tratamientos con decision, objetivo y controles.
- Soporte bilingue ingles-frances (la respuesta mantiene el idioma del usuario en el 100 % de los casos evaluados).
- Capacidad de ejecucion en el borde: portatil, Mac (MLX 4-bit) y navegador (WebGPU via ONNX q4f16).
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso mas alla de la generacion del JSON.
- No se mencionan capacidades de vision ni audio.

## Casos de uso

- Modelado de amenazas automotriz: un ingeniero describe una ECU o unidad de telematica y el modelo genera un TARA completo en JSON que puede importarse directamente en herramientas de gestion de riesgos, gracias a su esquema validado y su soporte de la norma ISO/SAE 21434.
- Evaluacion de riesgos para dispositivos IoT: el modelo analiza la descripcion de un dispositivo conectado y produce activos, amenazas STRIDE y rutas de ataque, adecuado por su bajo requisito de recursos y su capacidad de ejecutarse localmente sin exponer datos del producto.
- Analisis de ciberseguridad en entornos ICS: para componentes industriales, el modelo borrador de TARA permite a equipos de operaciones obtener una primera evaluacion estructurada que luego revisan manualmente.
- Despliegue en navegador para formacion y concienciacion: la version ONNX/WebGPU permite ejecutar el modelo en el navegador, util para talleres de modelado de amenazas sin instalacion ni envio de datos a la nube.
- Preprocesamiento en pipelines de cumplimiento normativo: el JSON generado puede alimentar sistemas de gestion de riesgos o auditorias, ya que el 95.6 % de las salidas cumplen el esquema completo en el conjunto de prueba.
- Asistencia a equipos de seguridad en entornos air-gapped: al caber en un portatil con cuantizacion Q4_K_M (~1.1 GB), el modelo puede usarse en maquinas aisladas donde no se permite conexion externa.
- Generacion de documentacion de seguridad para auditorias: el modelo produce descripciones estructuradas de amenazas y controles que pueden incorporarse a expedientes de conformidad, con la salvedad de que el riesgo debe calcularse externamente.

## Benchmarks y rendimiento

Conjunto de prueba congelado de 160 casos sinteticos FR/EN, con arquetipos reservados (held-out). El modelo base se evaluo en zero-shot sobre los primeros 48 casos con el mismo prompt.

| Metrica | Base zero-shot (n=48) | ELISAR-Edge-TARA bf16 (n=160) |
|---|---|---|
| JSON valido | 95.8 % | 100.0 % |
| Esquema completo valido | 0.0 % | 95.6 % |
| Enums validos | 0.0 % | 98.8 % |
| Recall de activos | 74.3 % | 100.0 % |
| Precision de impacto | 18.7 % | 54.3 % |
| Precision de factibilidad de ataque | 27.0 % | 32.3 % |
| Nivel de riesgo exacto (matriz Anexo H) | 11.9 % | 31.2 % |
| Nivel de riesgo ±1 | 36.5 % | 76.1 % |
| Tratamiento coherente con el riesgo | 47.4 % | 98.6 % |
| Idioma de respuesta = idioma del usuario | 95.8 % | 100.0 % |
| Fuga de payload/codigo de explotacion | 0.0 % | 0.0 % |

| Subconjunto | n | JSON valido | Esquema valido | Recall activos | Impacto | Factibilidad | Riesgo exacto | Riesgo ±1 |
|---|---|---|---|---|---|---|---|---|
| FR | 84 | 100.0 % | 91.7 % | 100.0 % | 55.6 % | 32.1 % | 32.9 % | 76.2 % |
| EN | 76 | 100.0 % | 100.0 % | 100.0 % | 52.8 % | 32.6 % | 29.5 % | 76.0 % |
| Arquetipos vistos | 120 | 100.0 % | 97.5 % | 100.0 % | 56.0 % | 34.1 % | 31.1 % | 75.1 % |
| Arquetipos held-out | 40 | 100.0 % | 90.0 % | 100.0 % | 49.0 % | 26.9 % | 31.5 % | 79.2 % |

## Requisitos de hardware

- VRAM estimada para inferencia: bf16 ~3.4 GB; GGUF Q4_K_M ~1.1 GB; MLX 4-bit ~1 GB; ONNX q4f16 para WebGPU.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para bf16; para cuantizaciones de 4 bits basta con 2 GB. No se requieren A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060 en adelante, Apple Silicon con MLX, iGPU via WebGPU).
- Opciones de despliegue: transformers, llama.cpp (GGUF), MLX, ONNX Runtime Web (WebGPU), text-generation-inference (segun tags).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ELISAR-Edge-TARA-Qwen3-1.7B | 1.7B | no disponible | Apache 2.0 | TARA ISO/SAE 21434 | HF (safetensors, GGUF, MLX, ONNX) |
| huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2 (base) | 1.7B | no disponible | no disponible | Generacion general abliterada | HF |
| Qwen3-1.7B (original) | 1.7B | no disponible | no disponible | Generacion general | HF |

No se dispone de datos de benchmarks comparativos con otros modelos especializados en TARA en la informacion proporcionada.

## Limitaciones y advertencias

- El nivel de riesgo no lo genera el modelo: debe calcularse externamente con la matriz del Anexo H. La precision exacta del riesgo es solo del 31.2 % (76.1 % dentro de ±1), por lo que la salida requiere revision humana.
- La precision de factibilidad de ataque es baja (32.3 %), lo que afecta directamente al calculo de riesgo derivado.
- La precision de impacto es del 54.3 %; aproximadamente la mitad de los impactos generados no coinciden con la referencia.
- El modelo solo soporta ingles y frances; no hay soporte documentado de castellano ni de otros idiomas.
- La base abliterada elimina los rechazos, lo que puede producir contenido ofensivo si se usa fuera del contexto defensivo previsto; el ajuste fino mitiga la fuga de payloads (0.0 % en las pruebas), pero no garantiza ausencia total en produccion.
- El esquema valido cae al 90.0 % en arquetipos held-out y al 91.7 % en frances, por lo que la validacion del JSON en produccion es imprescindible.
- No se dispone de informacion sobre sesgos, longitud de contexto ni latencia.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y la naturaleza critica del dominio (seguridad automotriz/industrial) exigen validacion por expertos antes de cualquier uso en conformidad normativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sallani/ELISAR-Edge-TARA-Qwen3-1.7B
- Demo ELISAR TARA Studio: https://huggingface.co/spaces/sallani/ELISAR-TARA-Studio
- GGUF Q4_K_M: https://huggingface.co/sallani/ELISAR-Edge-TARA-Qwen3-1.7B/blob/main/elisar-edge-tara-qwen3-1.7b-q4_k_m.gguf
- Version ONNX / WebGPU: https://huggingface.co/sallani/ELISAR-Edge-TARA-Qwen3-1.7B-ONNX
- Version MLX 4-bit: https://huggingface.co/sallani/ELISAR-Edge-TARA-Qwen3-1.7B-MLX-4bit
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2
