# palmaunai/fabra-stt-ca-conformer-transducer-large-v1

## Resumen

FABRA STT v1 es un modelo de reconocimiento automático del habla (ASR) especializado en catalán, desarrollado por Unai Palma (palmaunai) y publicado en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo `projecte-aina/stt_ca-es_conformer_transducer_large` de Projecte AINA / Barcelona Supercomputing Center, manteniendo la misma arquitectura y tokenizador, con aproximadamente 120 millones de parámetros.

El modelo emplea una arquitectura Conformer-Transducer (RNNT) implementada con la librería NeMo de NVIDIA, lo que lo hace lo suficientemente compacto para ejecutarse en CPU y muy rápido en GPU. Su relevancia radica en que reduce el WER (Word Error Rate) respecto al modelo base en todos los conjuntos de prueba catalanes evaluados, con mejoras de entre el 4 % y el 12 % según el conjunto, y añade una penalización del token *blank* en los pesos del *joint* que reduce las eliminaciones durante la decodificación.

El ajuste se realizó con aproximadamente 53,5 horas de audio catalán procedente de Common Voice y FLEURS, equilibrado por acento (central, balear, valenciano, noroccidental y septentrional), sin datos sintéticos. La licencia es CC BY 4.0, lo que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-Transducer (RNNT), NeMo |
| Parametros totales | ~120 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clip máximo de entrenamiento: 30 s) |
| Tipos de cuantizacion | no disponible (pesos en formato .nemo) |
| Idiomas soportados | catalán (ca) |
| Licencia | CC BY 4.0 |
| Formato de pesos | .nemo (NeMo) |

## Arquitectura y entrenamiento

El modelo es un Conformer-Transducer (RNNT) de aproximadamente 120 millones de parámetros, derivado del modelo base `projecte-aina/stt_ca-es_conformer_transducer_large` (revisión `1443963569fb64b5f24b758a6106b9279f9d4aed`). Comparte arquitectura y tokenizador con el modelo base; únicamente cambian los pesos. La entrada es audio mono a 16 kHz y la salida es texto en minúsculas y sin puntuación, igual que el modelo base.

El ajuste fino se realizó con aproximadamente 53,5 horas de datos: Common Voice catalán (CC0) equilibrado por acento (central, balear, valenciano, noroccidental y septentrional) y FLEURS ca train (CC BY 4.0), usando audio original sin datos sintéticos. La receta de entrenamiento empleó AdamW con learning rate 2e-5 y scheduler coseno, BatchNorm congelado, clips de hasta 30 segundos, 2×T4 y media de los 5 últimos checkpoints. Como innovación destacable, se aplicó una penalización del token *blank* (δ = 1,0) restando 1,0 al sesgo del *blank* en la capa final del *joint*; se trata de un cambio de pesos, no de arquitectura, equivalente a una *blank penalty* en decodificación, que reduce las eliminaciones.

## Capacidades

- Reconocimiento automático del habla en catalán (transcripción de audio a texto).
- Salida en minúsculas y sin puntuación, coherente con el modelo base.
- Manejo de audio mono a 16 kHz, con clips de hasta 30 segundos en entrenamiento.
- Robustez frente a silencio y ruido: 0 palabras inventadas en silencio o ruido entre −50 y −30 dBFS.
- Cobertura de variantes dialectales del catalán (central, balear, valenciano, noroccidental, septentrional), aunque puede normalizar algunas formas hacia el estándar central.
- No es un modelo *streaming*; para transcripción en directo es necesario trocear el audio.
- No dispone de soporte de tool calling, agentes ni capacidades multimodales más allá del ASR.

## Casos de uso

- Transcripción de reuniones y actas en catalán: el modelo puede transcribir grabaciones de hasta 30 segundos por clip (o troceadas) con WER de 2,29 % en Common Voice, adecuado para generar actas automáticas en entornos institucionales catalanoparlantes.
- Subtitulado y accesibilidad de contenido audiovisual: al ser un modelo de ~120 M de parámetros y ejecutable en CPU, permite generar subtítulos en catalán en pipelines de bajo coste sin depender de GPU dedicada.
- Atención al cliente por voz en catalán: integrable en sistemas de IVR o call centers para transcribir consultas de usuarios y alimentar sistemas de clasificación o enrutado posteriores.
- Documentación parlamentaria y administrativa: el modelo ha sido evaluado específicamente en el Parlamento de Cataluña (WER 11,80 en dev limpio y 13,33 en difícil) y en las Corts Valencianes (5,54 en clips cortos), lo que lo hace adecuado para transcripción de sesiones plenarias y actas oficiales.
- Investigación lingüística y corpus orales: útil para transcribir entrevistas, encuestas o grabaciones dialectales, con cobertura de las cinco variantes del catalán y un WER de 3,32 % en FLEURS ca.
- Sistemas de búsqueda y análisis de audio archivado: transcripción masiva de fondos sonoros en catalán para indexación y búsqueda por texto, aprovechando la velocidad de inferencia en GPU y la viabilidad en CPU.
- Integración en aplicaciones de dictado o asistentes de voz locales: al ser un modelo compacto (0,5 GB de repo) y con licencia CC BY 4.0, puede desplegarse en dispositivos con recursos limitados para dictado en catalán.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER %, misma normalización que la Arena del BSC):

| Conjunto | AINA (base) | FABRA v1 | Cambio |
|---|---|---|---|
| Common Voice catalán, test por acentos | 2,59 | 2,29 | −12 % |
| FLEURS ca, test | 3,57 | 3,32 | −7 % |
| Parlamento de Cataluña (dev, limpio) | 12,27 | 11,80 | −4 % |
| Parlamento de Cataluña (dev, difícil) | 14,50 | 13,33 | −8 % |
| Corts Valencianes (dev, clips cortos) | 6,02 | 5,54 | −8 % |
| Palabras inventadas en silencio o ruido (−50 a −30 dBFS) | — | 0 | — |

El autor indica que estas cifras son propias, medidas con un reproductor de la metodología de la Arena (que reproduce AINA: CV 2,59 frente a 2,55 publicado; FLEURS 3,57 frente a 3,77). Los resultados oficiales serán los que publique la Arena. Además, en un dev propio con hablantes no vistos, el WER pasa de 2,18 a 1,72. En fragmentos cortados a mitad de frase (trozos de 15 s), el rendimiento es similar al modelo base (WER 12,55 frente a 12,49).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con ~120 M de parámetros, el modelo es compacto y cabe holgadamente en GPU de gama media y en CPU.
- GPU recomendadas: el autor entrenó con 2×T4; para inferencia son suficientes GPUs consumer (por ejemplo, RTX 4090) o incluso CPU.
- Cabe en GPU consumer: sí, dado el tamaño (~120 M de parámetros) y el tamaño del repositorio (0,5 GB).
- Opciones de despliegue: NeMo (librería nativa, con `EncDecRNNTBPEModel.restore_from`), con descarga desde Hugging Face mediante `hf_hub_download`. No se mencionan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponible; el autor indica únicamente que es "muy rápido en GPU" y "suficientemente pequeño para funcionar en CPU".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / clip | WER CV ca | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FABRA STT v1 | ~120 M | 30 s (entrenamiento) | 2,29 | CC BY 4.0 | Hugging Face (palmaunai) |
| projecte-aina/stt_ca-es_conformer_transducer_large | ~120 M | 30 s (entrenamiento) | 2,59 | CC BY 4.0 | Hugging Face (projecte-aina) |

El modelo base es la alternativa directa y comparte arquitectura y tokenizador; FABRA v1 mejora el WER en todos los conjuntos evaluados. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está pensado para catalán; el modelo base era bilingüe catalán-castellano, pero el castellano no se ha evaluado en FABRA v1.
- Normalización dialectal: puede normalizar algunas formas dialectales hacia el estándar central.
- Convenciones de transcripción: los números se escriben en letras con guion ("noranta-cinc"), como en FLEURS/CV; otras convenciones pueden contar como error.
- Riesgo de alucinación: el autor reporta 0 palabras inventadas en silencio o ruido entre −50 y −30 dBFS, pero no se ofrecen garantías fuera de ese rango.
- Limitaciones de contexto: no es un modelo *streaming*; para transcripción en directo es necesario trocear el audio. En fragmentos cortados a mitad de frase rinde como el modelo base (WER 12,55 frente a 12,49 en trozos de 15 s).
- Transparencia de datos: se usaron otros clips de Common Voice de hablantes que también aparecen en el test de la Arena, por lo que el resultado de CV puede estar ligeramente favorecido; en un dev propio con hablantes no vistos la mejora también se observa (WER 2,18 → 1,72).
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es obligatorio citar el modelo y el modelo base (Projecte AINA / BSC), además de Mozilla Common Voice (CC0) y Google FLEURS (CC BY 4.0).
- Caveat de producción: el cambio de pesos de penalización del token *blank* (δ = 1,0) está declarado por el autor; quien evalúe el modelo debe tenerlo en cuenta.

## Enlaces

- Hugging Face: https://huggingface.co/palmaunai/fabra-stt-ca-conformer-transducer-large-v1
- Modelo base: https://huggingface.co/projecte-aina/stt_ca-es_conformer_transducer_large
- Mozilla Common Voice: https://commonvoice.mozilla.org/
- Google FLEURS: https://huggingface.co/datasets/google/fleurs
- Librería NeMo: https://github.com/NVIDIA/NeMo
