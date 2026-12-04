# RainKeyApp/rainkey-parakeet-tdt-v3-dkm4bit-coreml

## Resumen

RainKey parakeet-tdt-v3-dkm4bit-coreml es una conversión a Core ML del modelo de reconocimiento automático del habla (ASR) nvidia/parakeet-tdt-0.6b-v3, publicada por RainKeyApp. El artefacto principal es un encoder cuantizado a 4 bits mediante destilación con Differentiable K-Means (DKM) y empaquetado con palettización Core ML para ejecutarse en la Apple Neural Engine (ANE) de dispositivos Apple Silicon con 8 GB de memoria o más. El paquete completo ocupa aproximadamente 443 MB, con un encoder de 405,9 MB.

El modelo resuelve el problema de ejecutar ASR multilingüe europeo de calidad en hardware de consumo Apple sin depender de la nube. Cubre 25 idiomas europeos (incluido el español) y se distribuye como bundle Core ML `MLProgram` no cifrado, con submodelos complementarios (preprocesador, decoder y joint decision) heredados sin modificar de FluidInference.

La relevancia actual radica en dos factores: la compresión agresiva a 4 bits con pérdida mínima (coseno de 0,9739 frente al profesor FP16 en validación de 25 idiomas) y la orientación explícita a inferencia en el Neural Engine con latencias de decodificación muy bajas (unos 26,2 ms en ventana de 15 s ya calentado). Es un ejemplo de destilación sin etiquetas sobre corpus FLEURS con aumentación de ruido, aplicada a un modelo TDT (Token-and-Duration Transducer) de 0,6 mil millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT); encoder transformer + decoder + joint network |
| Parametros totales | 0,6 mil millones (modelo base nvidia/parakeet-tdt-0.6b-v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (DKMLinear4Bit, group_size=32, channel_axis=0) en encoder; FP16 en conv, LayerNorm y pos_bias |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML `.mlmodelc` (MLProgram, no cifrado); `parakeet_vocab.json` |

## Arquitectura y entrenamiento

El modelo base es un TDT (Token-and-Duration Transducer) de NVIDIA con 0,6 mil millones de parámetros, compuesto por un encoder, un decoder y una red conjunta (joint decision). La conversión de RainKeyApp mantiene intactos el preprocesador, el decoder, el JointDecisionv3 y el vocabulario de FluidInference, y sustituye únicamente el encoder por una versión cuantizada a 4 bits.

La compresión se realizó mediante destilación sin etiquetas (label-free) con Differentiable K-Means sobre las 25 lenguas europeas del corpus google/fleurs, con aumentación de ruido en el rango de 5 a 16 dB SNR (condiciones limpias y ruidosas). Las capas convolucionales, LayerNorm y pos_bias se preservaron en FP16, y el empaquetado LUT de Core ML se hizo en modo `unique` sin pérdida. Además se aplicó indexación estática de longitud en un solo paso para la ANE. El resultado es un encoder de 405,9 MB con un coseno de validación de 0,9739 frente al profesor FP16 (0,9749 en limpio, 0,9728 en ruidoso, con suelo por clip de 0,8475).

## Capacidades

- Reconocimiento automático del habla (transcripción) en 25 idiomas europeos, incluido el español.
- Decodificación TDT con predicción conjunta de tokens y duraciones, lo que permite alineamientos temporales implícitos.
- Inferencia en Apple Neural Engine mediante Core ML `CPU_AND_NE`, con carga en frío de aproximadamente 10,3 s y decodificación calentada de unos 26,2 ms en ventana de 15 s.
- Ejecución local sin conexión en dispositivos Apple Silicon de 8 GB o más.
- Soporte de audio limpio y ruidoso (entrenado con aumentación de 5 a 16 dB SNR).
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR ni modo de razonamiento explícito.

## Casos de uso

- Transcripción en tiempo real en apps iOS y macOS: el bundle Core ML se integra directamente en Xcode y se ejecuta en la ANE, con latencias de decodificación de decenas de milisegundos que permiten subtitulado en vivo sin conexión.
- Dictado por voz multilingüe en aplicaciones de productividad: al cubrir 25 idiomas europeos con un único modelo, se evita empaquetar varios modelos por idioma y se simplifica la gestión de idioma en la app.
- Notas de reuniones y actas: la transcripción local evita enviar audio sensible a servidores externos, un requisito habitual en entornos corporativos y sanitarios.
- Subtitulado de contenido audiovisual europeo: la cobertura de lenguas como búlgaro, croata, estonio, maltés o esloveno cubre idiomas con poca oferta de ASR de calidad en dispositivos.
- Accesibilidad: transcripción en vivo para personas con discapacidad auditiva en dispositivos de gama media Apple, gracias al objetivo de 8 GB de memoria.
- Procesamiento por lotes en el dispositivo: la baja latencia por ventana permite transcribir archivos de audio largos en local sin coste de API, útil para periodistas o investigadores que trabajan con material sensible.
- Integración en pipelines de análisis de llamadas o atención al cliente: la inferencia local con licencia CC BY 4.0 permite desplegar el modelo en estaciones de trabajo Apple sin depender de servicios externos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano del bundle | 405,9 MB (encoder); ~443 MB total |
| Carga en frio en ANE | ~10,3 s |
| Inferencia calentada en ANE (ventana de 15 s) | ~26,2 ms |
| Coseno de validacion vs. profesor FP16 (25 idiomas) | 0,9739 (0,9749 limpio / 0,9728 ruidoso) |
| Suelo por clip (peor caso) | 0,8475 |
| Paridad Core ML `CPU_AND_NE` | 0,9774 (clean_en) / 0,9806 (noisy_es) |

No se han publicado resultados de benchmarks estandar de ASR (WER, CER) en la informacion disponible.

## Requisitos de hardware

- Memoria: dirigido a dispositivos Apple Silicon con 8 GB o más (iPhone, iPad y Mac con chip M-series o A-series compatible con Core ML MLProgram de iOS 18).
- Ejecución en Apple Neural Engine mediante Core ML `CPU_AND_NE`; no requiere GPU dedicada ni CUDA.
- VRAM estimada: no aplica en el sentido tradicional; el bundle de ~443 MB se carga en memoria unificada y se ejecuta en la ANE.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, al ser un artefacto Core ML específico de Apple.
- Latencia: ~26,2 ms por ventana de 15 s de audio ya calentado; ~10,3 s de carga en frío.
- Throughput estimado: no disponible más allá de la métrica de latencia por ventana.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| RainKey parakeet-tdt-v3-dkm4bit-coreml | 0,6 B | 25 europeos | Core ML 4 bits, ANE | CC BY 4.0 | Cuantizado y optimizado para Apple Silicon |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | 25 europeos | NeMo / PyTorch | CC BY 4.0 | Modelo base FP16, sin compresión |
| FluidInference/parakeet-tdt-0.6b-v3-coreml | 0,6 B | 25 europeos | Core ML FP16 | CC BY 4.0 | Version Core ML sin cuantizar del mismo base |

No se dispone de datos de benchmarks comparativos de WER entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto es específico de Core ML y Apple Silicon; no puede ejecutarse en Linux, Windows ni GPUs NVIDIA.
- La cuantización a 4 bits introduce una pérdida medible frente al profesor FP16 (coseno 0,9739, peor clip 0,8475); en clips ruidosos o con acentos atípicos la degradación puede ser mayor.
- La validación se realizó con FLEURS, un corpus de lectura; el rendimiento en habla espontánea, conversacional o con ruido extremo no está documentado.
- No se han publicado métricas de WER/CER en la información disponible, por lo que la calidad real de transcripción es incierta.
- Riesgo de alucinación y errores de segmentación inherentes a los modelos ASR, especialmente en audio con solapamiento de hablantes o música de fondo.
- La licencia CC BY 4.0 exige atribución a NVIDIA, Google FLEURS, FluidInference y RainKeyApp; no incluye endoso por parte de NVIDIA.
- El paquete no está cifrado; si se distribuye dentro de una app, conviene revisar los términos de la App Store sobre modelos embebidos.
- No se documentan sesgos específicos por idioma o acento en la información disponible.
- El modelo solo realiza ASR; no soporta traducción, diarización ni comprensión semántica.

## Enlaces

- Hugging Face: https://huggingface.co/RainKeyApp/rainkey-parakeet-tdt-v3-dkm4bit-coreml
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Submodelos Core ML de referencia: https://huggingface.co/FluidInference/parakeet-tdt-0.6b-v3-coreml
- Corpus de calibración: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
