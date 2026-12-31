# prabanta-dev/LFM3-1.7B-JNS

## Resumen

LFM3-1.7B-JNS es una conversión de pesos del modelo LiquidAI/LFM3-1.7B (1.700 millones de parámetros) al formato JNS, propietario del motor de inferencia en C Janas-LLM. Lo publica el usuario prabanta-dev como parte del proyecto Janas, y su propósito es permitir la ejecución local del modelo en ordenadores convencionales, con o sin GPU, incluyendo aceleración por CPU, GPU y NPU.

El modelo base pertenece a la familia LFM3 de Liquid AI, orientada a inferencia local, y se distribuye aquí en cuantización Q4_K_M (1,10 GB). No se ha reentrenado ni podado nada: el archivo es el GGUF cuantizado por Liquid AI reescrito en el orden de lectura de Janas-LLM mediante la herramienta `gguf2jns`.

Su relevancia es acotada: solo es legible por Janas-LLM, no es compatible con la versión estable actual de Janas y Brebus (2026-12-28) y requiere compilar la rama `develop`. La licencia es la LFM Open License v1.0, que restringe el uso comercial a entidades con ingresos anuales inferiores a 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3 (familia Liquid, modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (archivo JNS de 1,10 GB) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | JNS (formato de Janas-LLM), convertido desde GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. La etiqueta de arquitectura es `lfm3`, y el proyecto Janas la describe como una arquitectura Liquid dentro de la familia LFM3 de Liquid AI. No se indican datos sobre número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF, DPO u otros).

La única innovación técnica documentada en esta ficha es la conversión de formato: el GGUF original de Liquid AI (`LFM3-1.7B-Q4_K_M.gguf`, revisión `cd0c74c5`) se reescribe con `gguf2jns` en el orden de lectura de Janas-LLM, conservando los metadatos. No hubo reentrenamiento ni poda.

## Capacidades

- Generación de texto en formato conversacional mediante la plantilla de chat del modelo, que el intérprete de Janas-LLM renderiza igual que Jinja2 (verificado en 36 de 36 conversaciones).
- Modo de razonamiento activable o desactivable ("etiquetas think").
- Llamada a herramientas (tool calling) en la notación de la plantilla de chat.
- Tokenización verificada frente a llama.cpp en texto multiescritura, emoji, espacios repetidos, marcas combinantes, joiners y contracciones (623 de 623 tokens coincidentes).
- Inferencia en CPU, GPU y NPU (verificada en Intel Core Ultra 9 185H con Arc GPU y AI Boost NPU).
- No se documentan capacidades de visión, audio, matemáticas ni multilingüismo específicas.

## Casos de uso

- Inferencia local en portátiles sin GPU dedicada: el formato JNS está pensado para el motor en C de Janas-LLM, que ejecuta el modelo en CPU; la verificación en CPU (289 de 300 posiciones coincidentes con llama.cpp token a token) respalda su uso en equipos de consumo.
- Aceleración en hardware Intel con NPU: el modelo se ha validado con 24 de 24 capas en FP16 sobre la NPU AI Boost (247 de 256 posiciones coincidentes en bloques de 64), lo que permite descargar trabajo de la CPU en equipos Intel Core Ultra.
- Ejecución híbrida GPU+NPU: la combinación de Arc GPU y NPU mantiene 247 de 256 posiciones coincidentes, útil para repartir capas y reducir la latencia en equipos con ambos aceleradores.
- Asistentes conversacionales con razonamiento opcional: el modelo admite activar o desactivar el modo de razonamiento, adecuado para alternar entre respuestas rápidas y respuestas con cadena de pensamiento según la tarea.
- Agentes con llamada a herramientas: el soporte de tool calling en la notación de la plantilla permite integrar el modelo en flujos de automatización que invocan funciones externas.
- Evaluación y desarrollo de motores de inferencia: el repositorio incluye una comparación posición a posición frente a llama.cpp sobre los mismos pesos cuantizados, útil para validar implementaciones de Janas-LLM en CPU, GPU y NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo reporta una verificación de equivalencia numérica frente a llama.cpp sobre una conversación de 300 tokens generada por el propio modelo:

| Dispositivo (Intel Core Ultra 9 185H, Arc GPU, AI Boost NPU) | Token más probable igual que llama.cpp |
|---|---:|
| CPU, token a token | 289 de 300 |
| CPU, bloques de 64 | 249 de 256 |
| GPU, bloques de 64 | 249 de 256 |
| GPU, pasada completa | logits de la CPU byte a byte |
| NPU, 24 de 24 capas completas (FP16), bloques de 64 | 247 de 256 |
| GPU y NPU juntos, bloques de 64 | 247 de 256 |

Las posiciones discrepantes son empates: los dos tokens más probables de llama.cpp están a menos de 0,33 de logit de distancia. No se midieron cifras de velocidad.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo JNS ocupa 1,10 GB en disco; la memoria de trabajo en inferencia no se especifica, pero al ser una cuantización Q4_K_M de 1,7B cabe holgadamente en memoria de CPU y en GPU de consumo.
- GPU recomendadas: no se indican modelos concretos; la verificación se realizó en la GPU integrada Intel Arc de un Core Ultra 9 185H.
- Cabe en GPU de consumo: sí, por tamaño (1,10 GB de pesos), aunque no hay lista de GPUs validadas.
- Opciones de despliegue: exclusivamente Janas-LLM (motor en C del proyecto Janas), con soporte de CPU, GPU y NPU. Requiere la rama `develop` de Janas hasta que la arquitectura `lfm3` se incorpore a una versión estable.
- Latencia y throughput: no disponibles; la model card indica explícitamente que no se midieron cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-JNS | 1,7B | no disponible | JNS (solo Janas-LLM) | LFM Open License v1.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | safetensors (modelo original) | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-GGUF | 1,7B | no disponible | GGUF (Q4_K_M y otras) | LFM Open License v1.0 | Hugging Face, compatible con llama.cpp |

La diferencia clave frente a las dos alternativas es el formato: el original y el GGUF son utilizables con ecosistemas estándar (transformers, llama.cpp), mientras que LFM3-1.7B-JNS solo funciona con Janas-LLM. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Compatibilidad restringida: el modelo solo lo lee Janas-LLM y no funciona con la versión estable actual de Janas y Brebus (2026-12-28) ni anteriores; requiere compilar la rama `develop`.
- Licencia restrictiva: LFM Open License v1.0 permite uso, modificación y redistribución con copia de la licencia y aviso de cambios, pero el uso comercial solo se concede a entidades con ingresos anuales inferiores a 10 millones de dólares (sección 5). No es Apache 2.0.
- Sin datos de rendimiento: no hay benchmarks publicados ni mediciones de latencia o throughput.
- Riesgo de alucinación: no documentado en la información disponible; aplica el riesgo habitual de un modelo de 1,7B.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe.
- Longitud de contexto: no disponible.
- Sesgos conocidos: no documentados.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria.
- La licencia del motor Janas (GPL-3.0-or-later) no se aplica a estos archivos de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/prabanta-dev/LFM3-1.7B-JNS
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF original: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Motor Janas (rama develop): https://github.com/prabanta-dev/janas/tree/develop
- Proyecto Janas: https://github.com/prabanta-dev/janas
