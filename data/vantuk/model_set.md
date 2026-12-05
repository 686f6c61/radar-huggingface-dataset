# Vantuk/model_set

## Resumen

Vantuk/model_set es un paquete de modelos orientado a la traduccion de voz a voz en dispositivo (on-device), publicado por el usuario Vantuk bajo licencia Apache 2.0. No se trata de un unico modelo de lenguaje, sino de un conjunto de 388 ficheros (1,877 GB) que encadenan varias etapas: deteccion de idioma hablado, reconocimiento automatico del habla (ASR) para vietnamita, ingles y coreano, evaluacion de viabilidad de la fuente, traduccion automatica y sintesis de voz (TTS) para coreano, vietnamita e ingles.

La pieza central de traduccion es un modelo GGUF de 1.601.173.504 parametros (aproximadamente 1,8B) denominado Hy-MT2-1.8B-Q4_0-enviko32k, cuantizado en Q4_0 y ejecutado sobre CPU mediante llama.cpp con aceleracion Arm KleidiAI (extensiones +dotprod+i8mm). El resto de componentes se reparten entre la NPU Qualcomm QNN HTP v75 (deteccion de idioma, evaluacion de viabilidad y decodificadores TTS) y la CPU mediante Sherpa-ONNX (ASR y TTS Piper).

El conjunto esta disenado para el chipset Snapdragon 8 Gen 3 (SM8650) en su variante Tier 2A, lo que lo hace relevante para aplicaciones de traduccion simultanea local sin conexion, con requisitos de privacidad estrictos o en entornos sin conectividad. Su valor practico reside en la integracion completa del pipeline (audio de entrada a audio de salida) y en el uso combinado de NPU y CPU para repartir la carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-modelo: ECAPA (LID), Gipformer y SenseVoice (ASR), transformer para traduccion (Hy-MT2-1.8B), Piper (TTS) |
| Parametros totales | 1.601.173.504 (modelo de traduccion; el resto de componentes no declara recuento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.000 tokens (sufijo enviko32k del modelo de traduccion) |
| Tipos de cuantizacion | Q4_0 (traduccion), INT8 (ASR SenseVoice y Gipformer) |
| Idiomas soportados | Vietnamita, ingles y coreano (ASR y TTS); direccion de traduccion EN/VI/KO |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (traduccion), ONNX (ASR, LID, TTS y eSpeak-NG), artefactos QNN para NPU |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de los modelos subyacentes; se limita a describir la composicion del pipeline y el reparto de etapas entre hardware. La etapa de traduccion emplea un transformer denso de aproximadamente 1,8B parametros, cuantizado a Q4_0 y empaquetado en GGUF, que se ejecuta en CPU con llama.cpp y las optimizaciones Arm KleidiAI (+dotprod+i8mm). Las etapas de ASR usan modelos Gipformer (vietnamita) y SenseVoice (ingles y coreano) en INT8 sobre Sherpa-ONNX, mientras que la deteccion de idioma hablado se basa en ECAPA y se ejecuta en la NPU QNN HTP v75.

La innovacion principal es la orquestacion hibrida: la NPU asume la deteccion de idioma, la evaluacion de viabilidad de la fuente y los decodificadores de los modelos TTS Piper (dec_128_2d), mientras que la CPU ejecuta los codificadores TTS (enc_dp_flow), el ASR y la traduccion. Los modelos TTS de coreano, vietnamita e ingles emplean eSpeak-NG como G2P para ingles y vietnamita. No se especifican datos sobre volumen de tokens de entrenamiento, composicion del dataset ni procesos de RLHF o DPO.

## Capacidades

- Traduccion de voz a voz entre vietnamita, ingles y coreano en un unico pipeline.
- Deteccion automatica del idioma hablado (spoken LID) mediante ECAPA.
- Reconocimiento automatico del habla para vietnamita (Gipformer INT8), ingles y coreano (SenseVoice INT8), con variante de ASR en streaming para coreano.
- Evaluacion de viabilidad de la fuente (source readiness) antes de la traduccion, ejecutada en NPU.
- Sintesis de voz para coreano (piper-ko-kss), vietnamita (piper-vi-vais1000) e ingles (piper-en-lessac).
- Ejecucion completamente en dispositivo, sin dependencia de servicios en la nube.
- Compatibilidad con endpoints (tag endpoints_compatible) para integracion en servicios.
- Soporte de imatrix para cuantizacion.
- No se declaran capacidades de tool calling, agentes, vision ni modo de razonamiento explicito.

## Casos de uso

- Traduccion simultanea presencial: el pipeline completo permite capturar voz en un idioma y reproducir la traduccion en otro, adecuado para conversaciones cara a cara entre hablantes de vietnamita, ingles y coreano sin conexion.
- Aplicaciones de viaje sin conectividad: al ejecutarse en un Snapdragon 8 Gen 3, puede integrarse en apps moviles que traduzcan menus, indicaciones o conversaciones en el extranjero sin roaming de datos.
- Atencion al cliente en entornos con privacidad estricta: el procesamiento local del audio evita enviar conversaciones a servidores externos, util en sectores regulados.
- Subtitulado y transcripcion local: las etapas de ASR (Gipformer y SenseVoice) pueden usarse de forma independiente para transcribir audio en vietnamita, ingles o coreano.
- Accesibilidad: la conversion de texto a voz con Piper permite leer contenido en voz alta en los tres idiomas soportados con latencia baja.
- Investigacion en sistemas embebidos: el reparto NPU/CPU documentado sirve como referencia para optimizar pipelines de voz en chipsets Qualcomm.
- Traduccion de documentos hablados: combinando ASR, traduccion (contexto de 32k tokens) y TTS se pueden generar versiones dobladas de grabaciones largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Objetivo principal: Qualcomm Snapdragon 8 Gen 3 (SM8650) con NPU QNN HTP v75; el conjunto esta ajustado a esta plataforma.
- Modelo de traduccion: aproximadamente 1,8B parametros en Q4_0, lo que implica del orden de 1 GB de pesos; cabe en memoria de un dispositivo movil de gama alta.
- ASR: modelos INT8 sobre CPU mediante Sherpa-ONNX, con huella reducida.
- TTS: ejecucion hibrida CPU (codificador) y NPU (decodificador), con fallback a CPU para vietnamita e ingles.
- Despliegue: llama.cpp (traduccion), Sherpa-ONNX (ASR y TTS), QNN para las etapas en NPU.
- VRAM y latencia: no disponibles; el diseno no esta orientado a GPU de escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vantuk/model_set | ~1,8B (traduccion) + ASR/TTS | 32k | Traduccion voz a voz on-device | Apache 2.0 | Hugging Face |
| SeamlessM4T (Meta) | no disponible en la informacion | no disponible | Traduccion voz a voz multilingue | no disponible | no disponible |
| Whisper + NLLB + TTS (pipeline manual) | variable | variable | Pipeline modular ASR/MT/TTS | variable por componente | no disponible |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura limitada a tres idiomas (vietnamita, ingles y coreano); no se declaran otros.
- El pipeline esta optimizado para Snapdragon 8 Gen 3 con QNN HTP v75; en otro hardware las etapas de NPU pueden no ejecutarse y requerir fallback a CPU.
- No hay benchmarks publicados, por lo que la calidad de traduccion y ASR no esta cuantificada.
- Riesgo de alucinacion y errores de traduccion inherente al modelo de 1,8B, especialmente en contextos tecnicos o dominios especializados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos subyacentes (Piper, SenseVoice, Gipformer, ECAPA) por si imponen condiciones adicionales.
- El repositorio tiene pocas descargas (207) y ningun like, lo que sugiere validacion comunitaria escasa.
- No se documentan sesgos especificos ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/Vantuk/model_set
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
