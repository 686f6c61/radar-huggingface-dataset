# ray0rf1re/hyperNix.4.0.3-pico

## Resumen

hyperNix.4.0.3-pico es un modelo de lenguaje conversacional de 3,53 millones de parámetros publicado por el usuario ray0rf1re en Hugging Face, basado en la arquitectura propietaria HyperNix0xV3 (denominada Tidepool + Keel). Se trata de un experimento de escala muy reducida, entrenado en una única GTX 1080 durante 399 pasos y 42,49 millones de tokens, orientado a generación de texto en inglés con formato ChatML.

El modelo no resuelve ninguna carencia del ecosistema: el propio autor recomienda explícitamente no utilizarlo. Su relevancia es, por tanto, documental y educativa: sirve como ejemplo reproducible de un pipeline completo de entrenamiento (tokenizador de 6.147 tokens, soporte nativo para el runtime `hypernix`, curva de pérdida, metadatos de entrenamiento y muestras de generación) ejecutado en hardware de consumo. Los pesos se distribuyen en fp32 con un tamaño de repositorio prácticamente nulo (0,0 GB reportados por el Hub) y una ventana de contexto de 1.664 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (Tidepool + Keel); d_model=192, 4 capas, 4 cabezas, d_ff=704 |
| Parametros totales | 3.530.900 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.664 tokens |
| Tipos de cuantizacion | fp32 (pesos nativos; no se documentan otros formatos) |
| Idiomas soportados | Ingles (en) |
| Licencia | mitnc-1.0 (MIT + NO CLAUDE) |
| Formato de pesos | safetensors (nativo de HyperNix) |

## Arquitectura y entrenamiento

La arquitectura HyperNix0xV3 combina dos componentes denominados Tidepool y Keel, sobre un transformer de 4 capas con dimensión de modelo 192, 4 cabezas de atención y una dimensión de feed-forward de 704. El tokenizador es propio y cuenta con 6.147 tokens, lo que implica un vocabulario muy reducido y una tokenización potencialmente frágil en inglés poco común. El formato de conversación es ChatML, con marcadores del tipo `|im_start|` y `|im_end|`, y la generación debe detenerse en los token IDs 6146 y 6144.

El entrenamiento consta de 399 pasos sobre 42.491.904 tokens con el optimizador AdamW. El calendario de tasa de aprendizaje aplica 100 pasos de calentamiento, una fase de meseta y una reducción coseno durante los últimos 99 pasos hasta 4e-05. La pérdida de validación bajó de 4,1219 a 3,5931 nats/token. No se documenta el uso de RLHF, DPO ni ajuste de seguridad.

## Capacidades

- Generación de texto libre en inglés, orientada a formato conversacional de un solo turno o multiturno breve.
- Seguimiento básico del formato ChatML si se aplican las plantillas y los tokens de parada indicados.
- Tokenizador propio de 6.147 entradas, con token IDs de parada documentados (6146 y 6144).
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta razonamiento multi-paso, modo thinking ni capacidades de visión o audio.
- Capacidad aritmética y factual muy limitada según las limitaciones declaradas por el autor.

## Casos de uso

- Aprendizaje sobre pipelines de entrenamiento: el repositorio incluye `train_info.json` y `loss.png`, de modo que un desarrollador puede reproducir la curva de pérdida y estudiar la evolución de 4,1219 a 3,5931 nats/token como referencia de un entrenamiento con ventana de 1.664 tokens.
- Desarrollo de plugins para el runtime `hypernix`: al ser un modelo nativo de esa librería, permite validar cargadores de `model.safetensors`, lectura de `config.json` y gestión de tokens de parada sin depender de transformadores estándar.
- Pruebas de integración de servidores de inferencia: con registro de sesión de 146 descargas, sirve para comprobar el arranque de un endpoint de `text-generation` con un modelo fp32 de 3,53 M de parámetros y verificar el corte de secuencia en los token IDs 6146 y 6144.
- Prototipado de plantillas ChatML: se puede usar para validar el formateo `{role}\n{content}` con marcadores de inicio y fin antes de aplicar la misma plantilla a modelos mayores.
- Docencia sobre tokenización: el tokenizador de 6.147 tokens permite analizar en clase las consecuencias de un vocabulario pequeño sobre la longitud efectiva de la secuencia dentro de una ventana de 1.664 tokens.
- Pruebas de regresión de infraestructura en GPU de gama baja: el modelo cabe con holgura en una GTX 1080 (hardware de entrenamiento) y puede actuar como recurso de smoke test en pipelines de CI antes de lanzar modelos mayores.
- Estimación de coste energético y de tamaño de pesos: con 3.530.900 parámetros en fp32 sirve para ejercicios de cálculo de memoria (aproximadamente 4 bytes por parámetro) y de huella del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento disponibles son la pérdida de validación (4,1219 → 3,5931 nats/token a lo largo de 399 pasos), los 42.491.904 tokens de entrenamiento y la ventana de contexto de 1.664 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: unos 14 MB para los pesos (3.530.900 parámetros × 4 bytes), más la memoria del estado de atención y del KV cache para 1.664 tokens con 4 capas y 4 cabezas.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el propio autor entrenó el modelo en una GTX 1080.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090) y previsiblemente en CPU sin problemas, dado el reducido tamaño.
- Opciones de despliegue: la librería nativa `hypernix` y la pipeline `text-generation` del Hub; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni existe versión GGUF.
- Latencia y throughput: no disponible. No se publican mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|---|
| hyperNix.4.0.3-pico | 3,53 M | 1.664 tokens | Ingles | mitnc-1.0 (MIT + NO CLAUDE) | Perdida de validacion 3,5931 nats/token | Hugging Face, runtime `hypernix` |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone información de modelos comparables en la documentación proporcionada; no se ofrecen cifras de terceros para no introducir datos no verificados.

## Limitaciones y advertencias

- El autor advierte explícitamente: "I DO NOT RECOMEND USING THIS MODEL"; se trata de un experimento de 3,53 M de parámetros.
- Se esperan errores factuales, aritmética débil y repeticiones en la generación.
- No ha recibido ajuste de seguridad ni alineamiento (sin RLHF ni DPO documentados), por lo que puede producir contenido inapropiado.
- El entrenamiento se limita a 42,49 millones de tokens, una cantidad muy reducida que explica la calidad baja de las respuestas.
- La ventana de contexto de 1.664 tokens restringe cualquier conversación multiturno a diálogos muy breves.
- Soporte exclusivo de inglés; no se documenta ningún otro idioma.
- El vocabulario de 6.147 tokens puede fragmentar términos comunes en muchas piezas y degradar la coherencia.
- Licencia MITNC-1.0: MIT con la restricción adicional "NO CLAUDE", que impide su uso en relación con Claude; conviene revisar `LICENSE` antes de cualquier uso comercial o redistribución.
- Formato de pesos propietario (`hypernix` / `safetensors` nativo) sin conversión documentada a formatos estándar como GGUF, lo que limita el despliegue en herramientas habituales.
- Sesgos conocidos: no disponible; el autor no documenta análisis de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4.0.3-pico
- Formato de chat (referenciado en la model card): https://huggingface.co/ray0rf1re/hyperNix.4.0.3-pico/blob/main/CHAT_FORMAT.md
- Directorio de ejemplos (referenciado en la model card): https://huggingface.co/ray0rf1re/hyperNix.4.0.3-pico/tree/main/examples
- Licencia (referenciada en la model card): https://huggingface.co/ray0rf1re/hyperNix.4.0.3-pico/blob/main/LICENSE
- Muestra de generacion: https://huggingface.co/ray0rf1re/hyperNix.4.0.3-pico/blob/main/GENERATION_SAMPLE.md
