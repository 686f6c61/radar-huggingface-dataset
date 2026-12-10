# ridloabelian/nusaspeak-speecht5-id

## Resumen

NusaSpeak v1.0 es un modelo de síntesis de voz (text-to-speech) para indonesio, desarrollado por el usuario ridloabelian y publicado en Hugging Face bajo licencia MIT. Se trata de un ajuste fino de `microsoft/speecht5_tts` (con el vocoder `microsoft/speecht5_hifigan`) entrenado exclusivamente sobre grabaciones humanas reales del corpus `google/fleurs` (subconjunto `id_id`, licencia CC-BY-4.0), sin datos sintéticos con licencia no comercial. El modelo se distribuye junto con un normalizador de texto indonesio determinista y grafos ONNX con caché KV para inferencia rápida en CPU y en navegador mediante WebAssembly.

El modelo aborda un problema concreto: la baja calidad de la síntesis TTS en indonesio cuando se parte de modelos multilingües sin ajuste, especialmente en la pronunciación de entidades locales (importes en rupias, porcentajes, fechas, horas con zonas WIB/WITA/WIT, números romanos, acrónimos administrativos como KTP, NIK, NPWP, BPJS, UMKM, PPN, SNBT, CPNS o QRIS). Según la model card, el ajuste fino reduce el WER de ida y vuelta (evaluado con Whisper) del 64,61 % al 33,73 % en un banco de pruebas propio de 300 muestras, y la recuperación de pronunciación de entidades del 4,94 % al 33,37 %.

La arquitectura subyacente es SpeechT5, un modelo encoder-decoder de tipo transformer para habla, con un tamaño de repositorio de 1,2 GB. El modelo se publica con pesos PyTorch en safetensors y artefactos ONNX (encoder, decoder con caché KV y postnet/vocoder). Está pensado para despliegues en CPU sin GPU dedicada: el RTF medido en CPU es de 0,9829 (40,259 s de CPU para 40,96 s de audio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (encoder-decoder transformer para habla) con vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; no se especifica límite de tokens de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen artefactos ONNX en FP32) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), ONNX (encoder, decoder con caché KV, postnet/vocoder) |

## Arquitectura y entrenamiento

El modelo se basa en SpeechT5, un transformer encoder-decoder diseñado para tareas de habla, combinado con el vocoder HiFi-GAN de `microsoft/speecht5_hifigan`. El ajuste fino se realizó sobre 1348 clips humanos reales de FLEURS (`id_id`) más 190 clips de validación, durante 16 épocas (2704 pasos) con una tasa de aprendizaje de 4e-05, empleando una Tesla T4 con 14,56 GB de VRAM. El mejor `val_loss` alcanzado fue 0,3813. No se emplearon datos sintéticos con licencia no comercial ni en el entrenamiento ni en la extracción de los presets de voz.

Como innovaciones destacables, el autor incluye un normalizador de texto indonesio determinista sin dependencias externas que expande importes, porcentajes, fechas, horas con zonas horarias y acrónimos antes de la síntesis. Además, se publican grafos ONNX con caché KV para el decoder, con diferencias numéricas verificadas frente a PyTorch: `max_diff=6,68e-06` en el encoder, `max_mel_diff=1,67e-06` en el decoder y `e2e_wav_diff=3,81e-03` en el vocoder. Los presets de voz multihablante se extrajeron mediante clustering de x-vectors con `speechbrain/spkrec-xvect-voxceleb` sobre el split de entrenamiento de FLEURS, sin fuga hacia el conjunto de prueba.

## Capacidades

- Síntesis de voz neuronal en indonesio a partir de texto.
- Normalización determinista de texto indonesio: importes en rupias, porcentajes, fechas, horas con zonas WIB/WITA/WIT, números romanos, números de teléfono y acrónimos administrativos (KTP, NIK, NPWP, BPJS, UMKM, PPN, SNBT, CPNS, QRIS).
- Cuatro presets de voz multihablante extraídos de hablantes reales: `wanita_standar` (F0 media 196,23 Hz), `pria_standar` (136,32 Hz), `cs_ramah` (279,56 Hz) y `narator_edukasi` (113,69 Hz).
- Inferencia en CPU mediante grafos ONNX con caché KV, y soporte de WebAssembly para ejecución en navegador.
- Salida de audio en formato WAV a través de la API `synthesize_wav`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede generar respuestas habladas en indonesio con el preset `cs_ramah`, pronunciando correctamente importes, fechas y acrónimos bancarios o administrativos gracias al normalizador integrado.
- Lectura de documentos financieros y regulatorios: con el preset `narator_edukasi`, permite convertir comunicados, artículos legales y avisos de vencimiento (por ejemplo, facturas de BPJS o plazos fiscales) en audio inteligible.
- Accesibilidad para personas con discapacidad visual: síntesis de contenido web o de aplicaciones en indonesio con una latencia en CPU cercana al tiempo real (RTF 0,9829), adecuada para lectura bajo demanda.
- Asistentes de voz embebidos en navegador: los grafos ONNX y el soporte WebAssembly permiten ejecutar la síntesis en el cliente sin depender de servidores, útil en aplicaciones web de bajo consumo.
- Educación y aprendizaje de idiomas: generación de material de escucha en indonesio con voces naturales y estables para cursos, podcasts o ejercicios de pronunciación.
- Sistemas de megafonía y avisos automatizados: anuncios en comercios, transporte o administraciones públicas con pronunciación correcta de cifras, horas locales y acrónimos institucionales.
- Integración en pipelines de microservicios: la licencia MIT y los artefactos ONNX permiten desplegar el modelo en contenedores sin GPU, con un coste de infraestructura reducido.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre NusaSpeak-Bench (n = 300), evaluados por ida y vuelta con `openai/whisper-small` en indonesio:

| Split / metrica | Muestras | speecht5_tts sin ajustar | NusaSpeak v1.0 |
|---|---:|---:|---:|
| WER global ida y vuelta (↓) | 300 | 64,61 % | 33,73 % |
| CER global ida y vuelta (↓) | 300 | 22,86 % | 17,33 % |
| WER en `test_fleurs_unseen` (↓) | 150 | 63,38 % | 21,09 % |
| CER en `test_fleurs_unseen` (↓) | 150 | 19,88 % | 8,29 % |
| WER en `test_domain_umkm_finance_gov` (↓) | 150 | 65,07 % | 38,41 % |
| CER en `test_domain_umkm_finance_gov` (↓) | 150 | 24,16 % | 21,30 % |
| Recuperación de pronunciación de entidades (↑) | 150 | 4,94 % | 33,37 % |
| Tasa de calidad de audio aceptable (↑) | 300 | 100,00 % | 100,00 % |

Además, la model card reporta una comparación de paridad ONNX frente a PyTorch sobre 24 clips: WER de 30,99 % en PyTorch frente a 29,21 % en ONNX.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ajuste fino se realizó en una Tesla T4 de 14,56 GB, pero la inferencia en FP32 con los grafos ONNX puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU y WebAssembly. Cualquier GPU con suficiente memoria para los pesos en FP32 (entorno a 1,2 GB de repositorio) debería servir.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con más de 2 GB de VRAM, aunque no se documenta un perfil específico.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (grafos encoder, decoder con caché KV y postnet/vocoder), y el paquete propio `nusaspeak` instalable con `pip install -e ".[dev,onnx]"`.
- Latencia y throughput: RTF de 0,9829 en CPU (40,259 s de CPU para 40,96 s de audio), lo que equivale aproximadamente a tiempo real en un solo núcleo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / idioma | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NusaSpeak v1.0 | no disponible | indonesio | MIT | Hugging Face, ONNX, WebAssembly | Ajuste fino específico para indonesio con normalizador y presets |
| microsoft/speecht5_tts | no disponible | multilingüe (entrenamiento en inglés principalmente) | MIT | Hugging Face, transformers | Modelo base sin ajuste; WER global del 64,61 % en el banco del autor |
| Coqui TTS (XTTS v2) | no disponible | multilingüe, incluido indonesio | CPML (no comercial) | Hugging Face, repositorio Coqui | Licencia no comercial, lo que limita su uso en producción |
| Meta MMS-TTS | no disponible | multilingüe (incluye indonesio) | CC-BY-NC 4.0 | Hugging Face | Licencia no comercial |

La comparativa se limita a los datos disponibles en la información proporcionada; no se han publicado métricas cruzadas con estos modelos alternativos en la model card.

## Limitaciones y advertencias

- El modelo solo soporta indonesio; no se ha validado para otros idiomas.
- El WER global de ida y vuelta sigue siendo del 33,73 %, lo que indica errores de pronunciación o inteligibilidad en una parte relevante de las síntesis, especialmente en el dominio financiero y gubernamental (WER del 38,41 %).
- La evaluación se realizó con Whisper como transcriptor, lo que introduce un sesgo propio del evaluador; no se reportan evaluaciones con oyentes humanos (MOS).
- No se documentan sesgos de género, acento o registro más allá de los cuatro presets extraídos de FLEURS, un corpus con cobertura limitada de variedades dialectales del indonesio.
- La licencia MIT permite uso comercial, pero el corpus de entrenamiento FLEURS está bajo CC-BY-4.0, lo que exige atribución en la distribución de datos derivados.
- No se especifican límites de longitud de texto de entrada; textos muy largos pueden requerir segmentación manual.
- No se documentan capacidades de clonación de voz ni de control de prosodia más allá de la selección de preset.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaspeak-speecht5-id
- Dataset de evaluación: https://huggingface.co/datasets/ridloabelian/nusaspeak-bench
- Space de demostración: https://huggingface.co/spaces/ridloabelian/nusaspeak-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusaspeak
- Modelo base TTS: https://huggingface.co/microsoft/speecht5_tts
- Modelo base vocoder: https://huggingface.co/microsoft/speecht5_hifigan
- Dataset de entrenamiento: https://huggingface.co/datasets/google/fleurs
