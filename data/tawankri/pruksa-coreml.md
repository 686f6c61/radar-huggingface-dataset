# tawankri/pruksa-coreml

## Resumen

Pruksa Core ML es una conversión no oficial a Core ML del modelo de reconocimiento automático del habla (ASR) Pruksa Thai ASR v3.0, desarrollado por Genius-Tree Co., Ltd. El modelo original parte de Pathumma ASR RNNT 0.6B de NECTEC y se ha ajustado mediante NVIDIA NeMo FastConformer-RNNT para transcripción de tailandés y tailandés-inglés en modo offline. Esta conversión, publicada por el usuario tawankri, empaqueta los pesos en formato Core ML para su ejecución nativa en el ecosistema Apple (macOS 15 o superior), con variantes INT8 y FP16.

El modelo resuelve el problema de la transcripción de voz en tailandés sin conexión a servicios en la nube, algo relevante para aplicaciones de privacidad, entornos sin red y despliegue en dispositivos Apple. Con 0,6 mil millones de parámetros y decodificación sobre utterances completas de hasta 30 segundos, ofrece un equilibrio entre precisión y consumo de recursos, con un CER de aproximadamente 7,1 sobre el conjunto de test FLEURS tailandés.

La relevancia actual radica en la disponibilidad de ASR multilingüe de calidad para idiomas con menos recursos como el tailandés, ejecutable localmente en hardware de consumo Apple mediante el Neural Engine. La conversión mantiene la licencia CC BY-SA 4.0 del original y documenta explícitamente las diferencias de conversión (decodificación greedy en lugar de beam search, front-end log-mel fuera de los grafos).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT (transducer, atención de contexto completo) |
| Parámetros totales | 0,6B (600 millones) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | utterances de hasta 30 s (ventanas fijas de 10, 20 y 30 s) |
| Tipos de cuantización | INT8 (linear symmetric por canal de salida) y FP16 |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Core ML (.mlpackage), assets binarios auxiliares (frontend.bin) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer-RNNT, una arquitectura transducer (RNN-T) con encoder Conformer optimizado, entrenado originalmente por NECTEC como Pathumma ASR RNNT 0.6B y ajustado por Genius-Tree para el modelo Pruksa v3.0. La conversión a Core ML se realizó con coremltools 9.0 en formato ML Program, con objetivo mínimo macOS 15 y cómputo FP16. El encoder se empaqueta como un paquete multifunción con una función por ventana fija (w1000, w2000, w3000 correspondientes a 10, 20 y 30 segundos); el audio más corto se rellena y se enmascara según la longitud válida.

La red de predicción y el joint se agrupan en un único grafo de paso greedy (step.mlpackage), con hasta 10 símbolos por frame según la configuración del modelo. La decodificación es greedy, no beam search con beam 6 como en la model card original, por lo que las cifras de CER de esta conversión no son directamente comparables con las del modelo original. El front-end log-mel queda fuera de los grafos (Assets/frontend.bin). Los pesos originales no se han modificado ni reentrenado; la variante INT8 aplica cuantización linear_symmetric por canal de salida y solo se conserva si su CER se mantiene dentro de 0,3 respecto a FP16.

## Capacidades

- Reconocimiento automático del habla en tailandés y en tailandés-inglés.
- Transcripción offline de utterances completas de hasta 30 segundos.
- Ejecución nativa en Apple Silicon mediante Core ML (Neural Engine o GPU).
- Dos variantes de precisión: INT8 (644 MB) y FP16 (1263 MB).
- Decodificación greedy integrada en un grafo de paso dedicado.
- Soporte de ventanas fijas de 10, 20 y 30 segundos con enmascaramiento por longitud válida.
- No incluye tool calling, capacidades de agente, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en tailandés en macOS: el modelo procesa utterances de hasta 30 s de forma local, sin enviar audio a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado offline de contenido en tailandés: la variante INT8 con encoder a 65 ms por llamada (p50) permite generar subtítulos en tiempo casi real en un Mac con Neural Engine.
- Aplicaciones de dictado en dispositivos Apple: integrable en apps macOS 15+ mediante Core ML, con carga inicial de 96 s y recargas posteriores de 100-160 s.
- Análisis de llamadas de atención al cliente en tailandés: la ventana de 30 s y el soporte bilingüe th/en permiten transcribir conversaciones cortas para su posterior procesamiento.
- Investigación en ASR de bajos recursos: sirve como referencia ejecutable localmente para comparar CER entre frameworks (PyTorch/NeMo frente a Core ML).
- Despliegue en entornos sin conectividad: al ser completamente offline, es adecuado para dispositivos aislados o con red limitada.
- Prototipado rápido en Apple Silicon: la variante INT8 con 165 MB de memoria pico permite ejecutar el modelo en equipos con 8 GB de RAM.

## Benchmarks y rendimiento

Resultados sobre 100 clips del split de test FLEURS tailandés (th_th, CC BY 4.0), CER tras el normalizador de texto VISAI. "Original" se refiere al modelo original en PyTorch/NeMo sobre CPU Linux, mismos clips y mismo scorer. Equipo de prueba: Apple M1, 8 GB.

| Variante | Unidad de cómputo | CER original | CER Core ML | Encoder ms p50 | Ops en ANE | Memoria pico MB |
|---|---|---|---|---|---|---|
| w8 (INT8) | Neural Engine | 7,10 | 7,08 | 65,44 | 81,6 % | 165 |
| w8 (INT8) | GPU | 7,10 | 7,13 | 335,49 | - | 275 |
| fp16 | Neural Engine | 7,10 | 7,06 | 9394,86 | - | 74 |
| fp16 | GPU | 7,10 | 7,10 | 226,13 | - | 274 |

Unidad de cómputo recomendada: `.cpuAndNeuralEngine` para la variante INT8 (encoder 65 ms por llamada p50, 154 ms p95; 81,6 % de las operaciones del encoder en el Neural Engine; primera carga 96 s, cargas posteriores 100-160 s, 165 MB pico). `.cpuAndGPU` también funciona para ambas variantes (INT8 335 ms, FP16 226 ms por llamada). La carpeta FP16 en `.cpuAndNeuralEngine` produce el mismo texto pero tarda 9,4 s por llamada en el equipo de 8 GB, por lo que se recomienda usarla en GPU.

## Requisitos de hardware

- VRAM/memoria: variante INT8 con 165 MB de memoria pico en Neural Engine y 275 MB en GPU; variante FP16 con 74 MB en Neural Engine y 274 MB en GPU.
- GPU recomendadas: no aplica GPU dedicada; el modelo está pensado para Apple Silicon (M1 y posteriores). No se documentan requisitos para GPU NVIDIA/AMD.
- Cabe en hardware de consumo: sí, en equipos Apple con 8 GB de RAM (probado en Apple M1, 8 GB).
- Opciones de despliegue: Core ML (coremltools 9.0, ML Program, macOS 15 mínimo). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un modelo ASR y no un LLM.
- Latencia y throughput: encoder INT8 en Neural Engine a 65,44 ms p50 y 154 ms p95 por llamada; INT8 en GPU a 335,49 ms; FP16 en GPU a 226,13 ms. Carga inicial de 96 s y recargas de 100-160 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pruksa Core ML (esta conversión) | 0,6B | utterances hasta 30 s | th, en | CC BY-SA 4.0 | Core ML (macOS 15+) |
| geniustree/pruksa (original) | 0,6B | utterances hasta 30 s | th, en | CC BY-SA 4.0 | PyTorch / NeMo |
| nectec/Pathumma-asr-rnnt-0.6b | 0,6B | no disponible | th (principalmente) | no disponible | PyTorch / NeMo |

El modelo original y la conversión comparten arquitectura y pesos; la diferencia principal es el formato de despliegue y la decodificación (beam 6 frente a greedy). Pathumma ASR RNNT 0.6B es el punto de partida de Pruksa y no se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por Genius-Tree, NECTEC ni NVIDIA.
- Decodificación greedy en lugar de beam 6, por lo que el CER no es directamente comparable con las cifras de la model card original.
- El front-end log-mel queda fuera de los grafos y debe gestionarse por separado (Assets/frontend.bin).
- La variante FP16 en Neural Engine es muy lenta (9,4 s por llamada en el equipo de prueba); se recomienda GPU para FP16.
- Requiere macOS 15 o superior y hardware Apple Silicon; no hay soporte documentado para otras plataformas.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente en audio ruidoso o con acentos no representados en el entrenamiento.
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a compartir obras derivadas bajo la misma licencia y a dar atribución.
- No se documentan sesgos específicos ni composición del dataset de entrenamiento en la información disponible.
- Solo se han publicado resultados sobre FLEURS tailandés; no hay datos de rendimiento en inglés ni en otros dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tawankri/pruksa-coreml
- Modelo original Pruksa: https://huggingface.co/geniustree/pruksa
- Modelo base Pathumma ASR RNNT 0.6B: https://huggingface.co/nectec/Pathumma-asr-rnnt-0.6b
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
