# Xylolabs/FRCRN_SE_16K-Tensix-BF16

## Resumen

FRCRN_SE_16K-Tensix-BF16 es una conversión de pesos del modelo de mejora de voz FRCRN_SE_16K, publicado originalmente por alibabasglab, al formato bfloat16 (BF16) para su ejecución en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo de conversión y empaquetado lo firma Xylolabs, y no introduce cambios en la arquitectura ni en los pesos más allá del plegado y el cambio de precisión.

FRCRN (Frequency-Recurrent Convolutional Recurrent Network) es una red neuronal convolucional-recurrente que opera sobre el espectro complejo de la señal de audio: recibe una representación espectral normalizada de una señal a 16 kHz (FFT de 640 puntos, salto de 320 muestras) y devuelve una máscara compleja que, aplicada al espectro de entrada, produce la señal mejorada. El objetivo es la supresión de ruido y la mejora de la inteligencia de la voz en entornos ruidosos.

El interés de esta ficha radica en que es un artefacto de despliegue específico para hardware Tenstorrent, no un modelo nuevo: sirve para llevar un modelo de mejora de voz de 23,76 millones de parámetros a NPU de bajo consumo en lugar de GPU convencional. El repositorio ocupa 0,05 GB en BF16 y no incluye el código de preprocesado ni de síntesis, que debe aportar la implementación consumidora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FRCRN (Frequency-Recurrent Convolutional Recurrent Network), convolucional-recurrente sobre espectro complejo |
| Parametros totales | 23.760.720 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio por tramas, no de texto) |
| Tipos de cuantizacion | BF16 (bfloat16); no se publican otras variantes |
| Idiomas soportados | no disponible (procesamiento de voz independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |
| Entrada | espectro complejo normalizado `[1, 2, 321, 51]` a 16 kHz, FFT de 640 puntos, salto de 320 |
| Salida | máscara compleja `tanh(u1) + tanh(u2)` en el mismo layout real/imaginario |
| Hardware objetivo | NPU Tenstorrent Tensix (Wormhole, Blackhole) |
| Tamano del repo | 0,05 GB (carpeta `bf16/`) |

## Arquitectura y entrenamiento

FRCRN es una red convolucional-recurrente que procesa el espectro complejo de la señal de voz. Combina capas convolucionales para modelar patrones locales en frecuencia y tiempo con capas recurrentes que capturan dependencias temporales, y produce dos ramas de salida (`u1` y `u2`) que se combinan mediante tangente hiperbólica para formar la máscara compleja final. La implementación consumidora debe aportar el enmarcado, la normalización, la aplicación de la máscara y la síntesis.

No se dispone de datos sobre el entrenamiento original (número de tokens o de horas de audio, composición del dataset, uso de RLHF/DPO) en la información proporcionada; esos detalles corresponden a la model card de alibabasglab/FRCRN_SE_16K, que es la fuente a citar. Esta conversión concreta no entrena ni ajusta el modelo: solo pliega los pesos y los almacena en BF16 para TTNN/Tensix, con un script de conversión (`convert_frcrn.py`) publicado bajo Apache-2.0.

## Capacidades

- Mejora de voz y supresión de ruido sobre audio a 16 kHz.
- Predicción de máscara compleja sobre el espectro, aplicable a la reconstrucción de la señal limpia.
- Procesamiento audio-a-audio (pipeline `audio-to-audio`).
- Ejecución en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante TTNN.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No es un modelo multilingüe en sentido lingüístico: procesa señal de voz, no texto.
- No incluye visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Limpieza de audio en llamadas VoIP: el modelo recibe el espectro de la señal del micrófono y devuelve una máscara que atenúa el ruido de fondo antes de la codificación, reduciendo el ancho de banda percibido y mejorando la inteligibilidad.
- Preprocesado para ASR: aplicar FRCRN antes de un reconocedor de voz para aumentar la relación señal-ruido en entornos ruidosos (call centers, coches, oficinas) y reducir la tasa de error del transcriptor.
- Captura de voz en dispositivos de borde con NPU Tenstorrent: al ser un modelo de 23,76 M de parámetros en BF16 (0,05 GB), cabe en aceleradores de bajo consumo y permite supresión de ruido local sin enviar audio a la nube.
- Reuniones y videoconferencia: mejora en tiempo real de la pista de micrófono de cada participante, con procesamiento por tramas de 320 muestras a 16 kHz.
- Postproducción de pódcasts y grabaciones de campo: limpieza de grabaciones con ruido estacionario o de fondo antes de la mezcla final.
- Telefonía y atención al cliente: integración en pasarelas de voz para mejorar la calidad percibida y la precisión de la analítica de llamadas.
- Investigación en mejora de voz: banco de pruebas para comparar la inferencia en NPU Tensix frente a CPU/GPU con el mismo checkpoint base.

## Benchmarks y rendimiento

La model card solo publica una comparación numérica de la máscara y el espectro mejorado (SNR) frente al modelo original en CPU:

| Metrica | Resultado |
|---|---|
| SNR de máscara/espectro mejorado, espectros normalizados reservados | 27,87 / 39,12 dB |
| SNR de máscara/espectro mejorado, espectros sintéticos | 17,46 / 17,66 dB |

No se han publicado resultados de benchmarks estándar (PESQ, STOI, DNSMOS, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 ocupa 0,05 GB; en CPU o GPU convencional la inferencia cabe en cualquier tarjeta con unos pocos cientos de MB libres, incluyendo GPUs integradas.
- GPU recomendadas: no aplica como requisito; el objetivo es NPU Tenstorrent Tensix (Wormhole, Blackhole). En GPU, cualquier modelo consumer reciente sirve para pruebas de referencia.
- Cabe en GPU consumer: sí, con margen amplio (RTX 3060, RTX 4090, etc.), aunque el destino previsto es la NPU.
- Opciones de despliegue: TTNN sobre Tenstorrent; en CPU/GPU, safetensors con PyTorch y una implementación propia del enmarcado, normalización, máscara y síntesis. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FRCRN_SE_16K-Tensix-BF16 (esta ficha) | 23,76 M | Mejora de voz FRCRN, BF16 | NPU Tensix | Apache-2.0 | Hugging Face |
| alibabasglab/FRCRN_SE_16K | no disponible | Mejora de voz FRCRN, checkpoint original | CPU/GPU | Apache-2.0 (segun el original) | Hugging Face |
| Alternativas de mejora de voz (p. ej. Demucs, DeepFilterNet) | no disponible | Supresion de ruido / separacion | CPU/GPU | variable | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo nuevo: hereda las limitaciones del checkpoint original de alibabasglab.
- No incluye el código de preprocesado, enmarcado, normalización, aplicación de máscara ni síntesis; el consumidor debe implementarlos.
- Diseñado para audio a 16 kHz con FFT de 640 puntos y salto de 320; usarlo con otras frecuencias de muestreo o configuraciones requiere adaptación.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta agentes ni tool calling.
- Riesgo de artefactos y distorsión en señales con ruido no estacionario o con voz solapada; el SNR publicado no equivale a calidad perceptual (PESQ/STOI no disponibles).
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse el `NOTICE` con el repositorio, revisión y cambios originales.
- La fecha de creación del repositorio (2026-11-12) y la actualización (2026-12-04) figuran en los metadatos; verificar la vigencia de los enlaces antes de desplegar.
- Sin datos publicados sobre sesgos, idiomas o dominios de audio fuera de los de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tensix-BF16
- Modelo base: https://huggingface.co/alibabasglab/FRCRN_SE_16K
- Repositorio de conversión (referenciado en la model card): https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix
- Script de conversión: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix/blob/main/bf16/convert_frcrn.py
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
