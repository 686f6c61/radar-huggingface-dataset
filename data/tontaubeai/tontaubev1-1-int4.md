# TontaubeAI/TontaubeV1.1-int4

## Resumen

TontaubeV1.1-int4 es la versión cuantizada a 4 bits del modelo de síntesis de voz TontaubeV1.1, desarrollado por TontaubeAI. Se trata de un sistema text-to-speech multilingüe orientado a clonación de voz expresiva, generación de audio de formato largo y streaming de baja latencia. El checkpoint ocupa 1,8 GB de descarga y está pensado para ejecutarse en GPUs pequeñas y en CPUs x86-64, lo que lo convierte en la opción por defecto del servidor de inferencia Tontaube.

El modelo emplea una arquitectura de cuatro predictores causales de codebook (CB0-CB3): CB0 genera audio semántico y duración a partir del texto, mientras que CB1-CB3, de tamaño progresivamente menor, añaden detalle acústico. El texto hablado se tokeniza a nivel de carácter, con controles de idioma y estilo codificados en BPE compacto. Respecto a TontaubeV1, esta versión incorpora cinco controles deslizantes de estilo (velocidad, pausas, entonación, tono y articulación nítida) y un adaptador VibeVoice que refina el audio decodificado.

Su relevancia actual radica en que ofrece clonación de voz multilingüe con un consumo de memoria contenido (unos 4 GiB al cargar y un pico de 6,5 GiB en GPUs con bf16) y soporte de ejecución en CPU, lo que rebaja la barrera de hardware para desplegar TTS de calidad en producción. Los idiomas principales son inglés y alemán, con soporte adicional de español, francés, italiano, neerlandés y portugués.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro predictores causales de codebook (CB0-CB3) con adaptador VibeVoice para refinado de audio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (GPTQ) |
| Idiomas soportados | en, de, es, fr, it, nl, pt |
| Licencia | tontaube-community-model-license-1.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se organiza en cuatro predictores causales de codebook. CB0 se encarga de generar el audio semántico y la duración a partir del texto de entrada; los modelos CB1, CB2 y CB3, de tamaño decreciente, añaden progresivamente detalle acústico hasta reconstruir la señal de audio final. El texto se tokeniza a nivel de carácter, mientras que los controles de idioma y estilo de habla se codifican mediante BPE compacto. La versión int4 incorpora además un adaptador VibeVoice que refina el audio ya decodificado.

El modelo se distribuye como un checkpoint cuantizado a 4 bits mediante GPTQ sobre el modelo base TontaubeV1.1. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Los estilos públicos predefinidos son `audiobook`, `conversational` y `agentic`, y la generación semántica utiliza por defecto una temperatura de muestreo de 0,7 con penalización de frecuencia de 0,1.

## Capacidades

- Síntesis de voz multilingüe en inglés, alemán, español, francés, italiano, neerlandés y portugués.
- Clonación de voz a partir de 5-60 segundos de audio limpio de un único hablante.
- Generación de audio de formato largo (long-form generation).
- Streaming de baja latencia para síntesis en tiempo real.
- Cinco controles deslizantes de estilo: `rate` (0-4), `pause` (0-4), `pitch_range` (0-5), `pitch_level` (0-4) y `legato` (0-2).
- Estilos predefinidos: `audiobook`, `conversational` y `agentic`.
- Normalización automática de nivel en referencias de voz muy bajas o muy altas antes de la codificación.
- Verbalizador opcional en inglés disponible por separado en `TontaubeAI/TontaubeV1-Verbalizer`.
- No soporta tool calling ni razonamiento multi-paso: es un modelo exclusivamente de text-to-speech.

## Casos de uso

- Audiolibros y narración larga: el modelo está diseñado para generación de formato largo y ofrece un estilo `audiobook` con control de velocidad y pausas, adecuado para convertir textos extensos en narraciones consistentes.
- Clonación de voz para asistentes personalizados: con 5-60 segundos de referencia se puede replicar la voz de un locutor concreto, útil para mantener una identidad de marca sonora en asistentes conversacionales.
- Agentes de voz conversacionales: el estilo `agentic` y el streaming de baja latencia permiten integrar el modelo en pipelines de respuesta hablada en tiempo real para atención al cliente o interfaces de voz.
- Doblaje y localización de contenido: el soporte de siete idiomas permite generar versiones habladas de un mismo guion en distintas lenguas, ajustando entonación y velocidad por idioma.
- Accesibilidad y lectura de textos: conversión de documentos, artículos o pantallas a audio con controles de velocidad y pausas para usuarios con discapacidad visual o dificultades de lectura.
- Prototipado en hardware modesto: al ejecutarse en CPU x86-64 con AVX2, FMA y F16C o en GPUs pequeñas, permite desarrollar y probar aplicaciones TTS sin infraestructura dedicada.
- Generación de contenido para podcasts y vídeos: los controles de tono y expresividad (`pitch_range`, `pitch_level`) permiten ajustar la entrega emocional según el tipo de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Descarga del checkpoint: 1,8 GB.
- Memoria GPU al cargar: aproximadamente 4 GiB en GPUs NVIDIA con soporte bf16 (Ampere o posterior).
- Pico de memoria GPU: aproximadamente 6,5 GiB.
- GPU recomendadas: cualquier NVIDIA Ampere o más reciente (por ejemplo, RTX 30/40, A100, H100) con al menos 8 GiB de VRAM.
- CPU: funciona en x86-64 Linux con AVX2, FMA y F16C y un compilador de C++.
- Cabe en GPUs de consumo: sí, en tarjetas con 8 GiB o más de VRAM.
- Despliegue: requiere el servidor de inferencia Tontaube (repositorio `craitech/tontaube`, rama v1.4.1) con backend lite; no es un checkpoint compatible con `AutoModelForCausalLM`. Instalación vía `pip install tontaube` (Python 3.12) o clonando el repositorio. Soporta ejecución en CPU con `LITE_DEVICE=cpu` y dispone de interfaz web y Docker.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos que permitan una comparación rigurosa. Como referencia cualitativa, existen otros sistemas TTS multilingües con clonación de voz (por ejemplo, XTTS-v2 de Coqui o Bark de Suno), pero no se dispone de sus cifras en esta ficha para comparar parámetros, contexto o rendimiento de forma verificable.

## Limitaciones y advertencias

- No es un checkpoint autónomo: requiere el servidor de inferencia Tontaube y su backend lite; no funciona como `AutoModelForCausalLM` estándar.
- La licencia `tontaube-community-model-license-1.0` es de tipo "other" y debe revisarse antes de cualquier uso comercial; no se detallan en la información disponible las restricciones concretas.
- La clonación de voz conlleva riesgos de suplantación de identidad y uso indebido; es responsabilidad del integrador obtener consentimiento y aplicar salvaguardas.
- El modelo está orientado a TTS: no realiza razonamiento, generación de código ni tool calling, por lo que no debe emplearse fuera de su dominio.
- El soporte de idiomas es desigual: inglés y alemán son los idiomas principales, mientras que español, francés, italiano, neerlandés y portugués son secundarios y pueden presentar menor calidad.
- La calidad de la clonación depende de la referencia: se requieren 5-60 segundos de audio limpio de un único hablante; referencias ruidosas o con múltiples hablantes degradan el resultado.
- No se han publicado métricas objetivas de calidad (MOS, similitud de hablante, WER) en la información disponible, lo que dificulta evaluar su rendimiento frente a alternativas.
- Al ser una cuantización int4, puede existir una ligera pérdida de calidad respecto al modelo base TontaubeV1.1 en bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TontaubeAI/TontaubeV1.1-int4
- Modelo base: https://huggingface.co/TontaubeAI/TontaubeV1.1
- Licencia: https://huggingface.co/TontaubeAI/TontaubeV1.1-int4/blob/main/LICENSE
- Verbalizador opcional: https://huggingface.co/TontaubeAI/TontaubeV1-Verbalizer
- Informe técnico de TontaubeV1: https://tontaube.ai/papers/tontaube-v1-technical-report.pdf
- Playground online: https://tontaube.ai/playground
- Repositorio de inferencia: https://github.com/craitech/tontaube
