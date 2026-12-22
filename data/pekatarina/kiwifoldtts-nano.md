# Pekatarina/KiwifoldTTS-Nano

## Resumen

KiwifoldTTS-Nano (v7 Studio) es un modelo de síntesis de voz (text-to-speech) en inglés, mono-hablante, a 24 kHz, desarrollado por Pekatarina. Se trata de un sistema 100 % no autorregresivo basado en flow matching con un vocoder Vocos, con 21,13 M de parámetros totales (14,60 M acústicos y 6,53 M del vocoder Full-IO Vocos). Su propuesta principal es ofrecer calidad de estudio en un paquete extremadamente pequeño, pensado para inferencia en el borde (edge AI) y hardware de consumo.

El modelo se distribuye como un único fichero `.safetensors` autocontenido en cinco niveles de precisión, desde FP32 (80,81 MiB) hasta cuantizaciones INT4-LSQ + INT8 de apenas 14,70 MiB. Todos los niveles reportan un UTMOS igual o superior a 4,20 sobre el conjunto `PROD_SUITE_20`, con una SNR de forma de onda de al menos +12,89 dB frente al modelo maestro FP32 de 47,8 M de parámetros. Es relevante ahora porque demuestra que un TTS de calidad competitiva puede ejecutarse en CPU de cuatro hilos a velocidades superiores a la de tiempo real, lo que abre la puerta a asistentes de voz locales sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching no autorregresivo + vocoder Vocos (Full-IO) |
| Parametros totales | 21,13 M (14,60 M acústicos + 6,53 M Vocos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32, FP16, INT8-g64, INT4-LSQ + INT8 Voc, LittleBit-2 Hybrid Q-SFT |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fichero único autocontenido) |

## Arquitectura y entrenamiento

La arquitectura es completamente no autorregresiva: un componente acústico de 14,60 M de parámetros genera representaciones mediante flow matching y un vocoder Vocos Full-IO de 6,53 M de parámetros las convierte en forma de onda a 24 kHz. Al no depender de generación token a token, la latencia es baja y predecible, lo que explica las velocidades reportadas (hasta 89,4× en GPU y 9,18× en CPU de cuatro hilos respecto a tiempo real).

El autor menciona un modelo maestro FP32 de 47,8 M de parámetros ("Gold Master") como referencia para medir la SNR de las variantes cuantizadas. Sin embargo, no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Las cuantizaciones emplean esquemas específicos como INT4-LSQ (least-squares quantization) y LittleBit-2 Hybrid Q-SFT, con verificación explícita de que no hay "reward hacking" en la métrica UTMOS (`l_mos = 0.0`).

## Capacidades

- Síntesis de voz en inglés a 24 kHz, mono-hablante, con calidad de estudio (UTMOS ≥ 4,20 en todos los niveles).
- Generación no autorregresiva con latencia baja y predecible, adecuada para tiempo real.
- Ejecución en CPU (4 hilos) a velocidad superior a tiempo real (6,79×–9,18× según variante).
- Cuantización agresiva con degradación mínima: la variante INT4-LSQ + INT8 (14,70 MiB) mantiene UTMOS 4,259 y WER 0,21 %.
- Empaquetado en un único `.safetensors` sin dependencias de código externas más allá del propio módulo `modeling_kiwifold_nano.py`.
- No se documentan capacidades de clonación de voz, multilingüismo, control de emoción, tool calling ni agentes.

## Casos de uso

- Asistentes de voz locales en dispositivos de borde: el modelo cabe en 14,70 MiB en su variante INT4 y corre a 6,79× tiempo real en CPU de cuatro hilos, lo que permite integrar TTS en Raspberry Pi, móviles o sistemas embebidos sin GPU.
- Atención al cliente automatizada con mensajes pregrabados dinámicamente: la calidad UTMOS 4,259 y el WER del 0,21 % en la variante por defecto son suficientes para locuciones de confirmación de pedidos, avisos de estado y respuestas cortas.
- Sistemas de accesibilidad (lectores de pantalla): la baja huella de memoria y la ejecución en CPU facilitan la integración en sistemas operativos y aplicaciones de escritorio sin requerir aceleración hardware.
- Anuncios y avisos en transporte público o comercios: la SNR de +13,56 dB frente al maestro FP32 garantiza una forma de onda limpia para reproducción en altavoces de baja calidad.
- Prototipado rápido de interfaces conversacionales: el paquete autocontenido y la API Python mínima permiten montar un pipeline TTS en minutos sin infraestructura de serving compleja.
- Generación de audio para pruebas y datasets sintéticos: el WER bajo y la consistencia entre variantes cuantizadas permiten generar corpus de audio etiquetado en inglés a gran escala con coste computacional mínimo.
- Integración en pipelines de CI/CD para pruebas de regresión de audio: las cinco variantes con métricas verificadas permiten comparar calidad y velocidad de forma reproducible.

## Benchmarks y rendimiento

Datos reportados por el autor sobre `PROD_SUITE_20` (cargadores de producción sin modificar):

| Variante | Tamano | UTMOS ↑ | WER ↓ | Spk Sim ↑ | Comb ↑ | WavSNR vs Master ↑ | Velocidad GPU / CPU-4T |
|---|---:|---:|---:|---:|---:|---:|---:|
| INT4-LSQ Ac + INT8 Voc (por defecto) | 14,70 MiB | 4,259 | 0,21 % | 0,9684 | 0,9802 | +13,56 dB | 87,8× / 6,79× |
| LittleBit-2 Hybrid Q-SFT | 14,16 MiB | 4,236 | 0,71 % | 0,9694 | 0,9756 | +13,33 dB | 84,6× / 8,63× |
| INT8-g64 | 21,15 MiB | 4,217 | 0,80 % | 0,9675 | 0,9833 | +12,89 dB | 89,4× / 8,11× |
| FP16 | 40,42 MiB | 4,232 | 0,80 % | 0,9672 | 0,9841 | +12,89 dB | 85,7× / 9,18× |
| FP32 | 80,81 MiB | 4,241 | 0,80 % | 0,9672 | 0,9842 | +12,89 dB | 88,8× / 8,96× |

No se han publicado resultados de benchmarks adicionales (como MMLU o HumanEval, no aplicables a un modelo TTS) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las variantes; la variante FP32 ocupa 80,81 MiB de pesos y la INT4 apenas 14,70 MiB, por lo que el cuello de botella es el estado de activación del vocoder, no los pesos.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente; el modelo está optimizado para edge AI, por lo que no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX con más de 1–2 GB de VRAM, e incluso en iGPU.
- Ejecución en CPU: soportada de forma nativa; el autor reporta 6,79×–9,18× tiempo real en CPU de cuatro hilos.
- Opciones de despliegue: el paquete incluye `inference.py` y un módulo `modeling_kiwifold_nano.py` con API Python (`KiwifoldNanoTTS.from_pretrained` + `synthesize`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un TTS no autorregresivo).
- Latencia y throughput: expresados como múltiplos de tiempo real (87,8×–89,4× en GPU; 6,79×–9,18× en CPU de cuatro hilos), según la variante.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks de modelos comparables en la información disponible, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas como Piper, Kokoro o XTTS. Las diferencias cualitativas observables son el tamaño extremadamente reducido (14–80 MiB), la licencia Apache 2.0 permisiva y el enfoque en inglés mono-hablante con cuantización específica para edge AI.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Es mono-hablante: no se documenta clonación de voz ni selección de hablante.
- El conjunto de evaluación (`PROD_SUITE_20`) y las métricas (UTMOS, WER, Spk Sim) son reportados por el autor; no hay validación independiente en la información disponible.
- El modelo tiene muy pocas descargas (37) y ningún "like", lo que sugiere un proyecto reciente y sin adopción amplia; conviene validar en producción antes de confiar en él.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, pero al ser un TTS, el riesgo principal es la pronunciación incorrecta de nombres propios, siglas o números fuera del dominio de entrenamiento.
- Licencia Apache 2.0: permite uso comercial sin restricciones significativas, siempre que se conserve el aviso de licencia.
- No se especifican requisitos de atribución adicionales ni cláusulas de uso responsable más allá de la licencia estándar.
- La fecha de creación del repositorio (2026-12-22) es posterior a la fecha actual en algunos contextos; conviene verificar la vigencia y el mantenimiento del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/Pekatarina/KiwifoldTTS-Nano
- Fichero de pesos por defecto: https://huggingface.co/Pekatarina/KiwifoldTTS-Nano/resolve/main/quantized/model_int4_qsft.safetensors
- Módulo de inferencia: https://huggingface.co/Pekatarina/KiwifoldTTS-Nano/resolve/main/modeling_kiwifold_nano.py
- Script de inferencia: https://huggingface.co/Pekatarina/KiwifoldTTS-Nano/resolve/main/inference.py
- Muestras de audio: https://huggingface.co/Pekatarina/KiwifoldTTS-Nano/tree/main/samples
