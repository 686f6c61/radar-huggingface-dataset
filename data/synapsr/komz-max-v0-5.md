# Synapsr/komz-max-v0.5

## Resumen

Komz Max v0.5 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón (incluidos los cuatro dialectos, con atención particular al gwenedeg o vannetais) y en francés, desarrollado por Synapsr dentro de la familia Komz. Se trata de un fine-tuning de whisper-large-v3-turbo convertido a CTranslate2 y distribuido en formato faster-whisper, por lo que funciona como reemplazo directo en pipelines existentes de faster-whisper sin cambios de API.

El modelo resuelve un problema concreto: la transcripción fiable de audio en bretón, una lengua de bajos recursos con muy poca cobertura en los sistemas ASR generalistas, manteniendo además un rendimiento sólido en francés para escenarios bilingües (radio, entrevistas, medios públicos). Se publica en FP16 (1,62 GB) e INT8 (819 MB), con licencia MIT, lo que facilita su integración tanto en servidores como en equipos modestos.

Es relevante ahora porque el autor lo ha marcado como versión archivada: existe una versión posterior (komz-max-v1.1) con mejoras sustanciales (Selaou 12,55 %, Public Gold 33,29 %, Vannetais 10,30 % y 9 veces menos alucinaciones RAW). v0.5 se conserva por reproducibilidad, pero para proyectos nuevos se recomienda migrar a v1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) whisper-large-v3-turbo, convertido a CTranslate2 |
| Parametros totales | no disponible (derivado de whisper-large-v3-turbo, ~809 M en el original; no confirmado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la ficha) |
| Tipos de cuantizacion | FP16 (1,62 GB) e INT8 (819 MB) |
| Idiomas soportados | bretón (br, incluidos gwenedeg/vannetais) y francés (fr) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin), compatible con faster-whisper; tamano del repo 2,4 GB |

## Arquitectura y entrenamiento

El modelo parte de whisper-large-v3-turbo de OpenAI, un transformer encoder-decoder con decodificador reducido a 4 capas, y se ha ajustado (fine-tuning) sobre el checkpoint previo Synapsr/komz-max-v0.4. La conversión a CTranslate2 permite ejecutar inferencia con faster-whisper, con soporte de cuantización FP16 e INT8 y decodificación con beam search (los resultados publicados usan beam=5).

No se dispone en la información proporcionada de detalles sobre el número de tokens de audio de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en ASR). Sí se documenta el uso de prompts de contexto (por ejemplo, prompt="Gwenedeg") para mejorar el reconocimiento del dialecto vannetais, y se menciona en la documentación del proyecto la existencia de datos de evaluación propios (Selaou) y de advertencias sobre contaminación con Common Voice 22.0 en versiones posteriores.

## Capacidades

- Transcripción de voz a texto (speech-to-text) en bretón y francés, con soporte de los cuatro dialectos del bretón, incluido el gwenedeg/vannetais.
- Reconocimiento bilingüe bretón-francés en audio de radio y medios.
- Decodificación con beam search (beam=5 en los resultados publicados) y modo sin timestamps (without_timestamps=True en la configuración principal).
- Soporte de prompts de contexto para sesgar el reconocimiento hacia un dialecto concreto (p. ej., prompt="Gwenedeg").
- Ejecución en FP16 e INT8 mediante faster-whisper / CTranslate2.
- No dispone de capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso: es exclusivamente un modelo ASR.

## Casos de uso

- Archivado y transcripción de radio en bretón: el modelo está evaluado específicamente sobre audio de radio bretón (Selaou-Expert-Clean, Selaou-Gold), con WER en torno al 14 %, lo que lo hace adecuado para digitalizar emisiones de radios asociativas y medios en lengua bretona.
- Subtitulado de contenido audiovisual bilingüe bretón-francés: su rendimiento en francés (WER 11,28 % en el test de radio francesa) permite procesar programas con intervenciones en ambos idiomas sin cambiar de modelo.
- Procesamiento de dialecto vannetais: con el prompt "Gwenedeg" el WER baja a 12,50 % (CER 4,42 %) en el conjunto ciego de evaluación, por lo que es útil para entrevistas y grabaciones de hablantes de gwenedeg.
- Integración en pipelines existentes de faster-whisper: al ser un modelo CTranslate2, se puede sustituir el checkpoint de Whisper por este sin reescribir el código de inferencia, manteniendo la API de faster-whisper.
- Despliegue en equipos con recursos limitados: la variante INT8 (819 MB) permite ejecutar transcripción en CPU o GPU de gama media con una degradación mínima (WER 14,42 % frente a 14,09 % en FP16 en Selaou-Expert-Clean).
- Investigación lingüística y corpus orales: la salida de transcripciones con CER bajo (7,54-7,76 % en los conjuntos Selaou) facilita la creación de corpus anotados para estudios del bretón.
- Evaluación comparativa de ASR para lenguas de bajos recursos: sirve como línea base reproducible (el repositorio se mantiene intacto) frente a versiones posteriores de la familia Komz.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`). Configuración principal: FP16, beam=5.

| Conjunto de evaluación | Métrica | FP16, beam=5 | INT8, beam=5 |
|---|---|---|---|
| Selaou-Expert-Clean Breton Radio (365 segs) | WER | 14,09 | 14,42 |
| Selaou-Expert-Clean Breton Radio (365 segs) | CER | 7,58 | 7,76 |
| Selaou-Gold v1 Breton Radio (410 segs) | WER | 14,11 | 14,42 |
| Selaou-Gold v1 Breton Radio (410 segs) | CER | 7,54 | 7,72 |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 segs), prompt=Gwenedeg | WER | 12,50 | 12,62 |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 segs), prompt=Gwenedeg | CER | 4,42 | 4,50 |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 segs), default | WER | 13,28 | no disponible |
| Selaou-Vannetais-Eval Blind Gwenedeg (559 segs), default | CER | 4,64 | no disponible |
| Public Gold Breton Dev (2.725 segs; 91,8 % BSDB/CRBC + 7,7 % Lingua Libre) | WER | 37,40 | 37,48 |
| Public Gold Breton Dev (2.725 segs) | CER | 20,09 | 20,23 |
| Public Gold Breton Dev, subconjunto 600 segs (paridad v4) | WER | 39,15 | no disponible |
| Mozilla Common Voice 22.0 Bretón (2.865 segs) | WER | 5,55 | 5,37 (beam=5); 4,75 (beam=1) |
| Mozilla Common Voice 22.0 Bretón (2.865 segs) | CER | 1,34 | no disponible |
| French Radio 20 Blind Bilingual (20 segs) | WER | 11,28 | 11,47 |
| French Radio 20 Blind Bilingual (20 segs) | CER | 5,32 | 5,29 |

Nota: el autor advierte de una salvedad (caveat) respecto a Common Voice 22.0, por lo que esos resultados deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en FP16 y 0,8 GB en INT8 solo para los pesos; con overhead de runtime de faster-whisper, el consumo real es algo superior (del orden de 2-3 GB en FP16 y 1-1,5 GB en INT8, estimación orientativa no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP16 (RTX 3050, RTX 4060, T4, L4); en INT8 puede ejecutarse incluso en CPU con un rendimiento razonable.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer actuales, incluidas las de gama de entrada.
- Opciones de despliegue: faster-whisper (librería nativa del modelo), CTranslate2 directamente, y servidores compatibles con la API de Whisper; no se mencionan vLLM, llama.cpp ni Ollama (no aplicables a este formato).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | WER bretón (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Max v0.5 | Fine-tune de whisper-large-v3-turbo (CTranslate2) | br, fr | Selaou ~14,1 %; Public Gold 37,40 %; Vannetais 12,50 % (con prompt) | MIT | Hugging Face (archivado, se recomienda v1.1) |
| Komz Max v1.1 | Versión posterior de la misma familia | br, fr | Selaou 12,55 %; Public Gold 33,29 %; Vannetais 10,30 %; 9× menos alucinaciones RAW | MIT (según la familia) | Hugging Face |
| Komz Max v1 | Versión flagship posterior | br, fr | Public Gold 33,84 %; Selaou 13,55 %; Vannetais 10,09 %; FR 9,18 % | no disponible en la información | Hugging Face |
| whisper-large-v3-turbo (OpenAI) | Modelo base | multilingüe (incluye br) | no disponible | MIT | Hugging Face / OpenAI |

No se dispone de datos de benchmarks de whisper-large-v3-turbo en bretón en la información proporcionada para comparar directamente.

## Limitaciones y advertencias

- Versión archivada: el propio autor indica que v0.5 está superada por komz-max-v1.1 y recomienda esta última para proyectos nuevos; v0.5 solo se mantiene por reproducibilidad.
- Resultados no verificados: todos los benchmarks del model-index tienen `verified: false` y proceden del autor.
- Caveat de Common Voice 22.0: el autor advierte explícitamente de una salvedad en la evaluación sobre CV22, por lo que el WER de 5,55 % no debe tomarse como comparable sin revisar dicha advertencia.
- Riesgo de alucinación: la documentación de versiones posteriores menciona la reducción de alucinaciones RAW (9× menos en v1.1), lo que implica que v0.5 presenta una tasa de alucinaciones mayor en audio difícil o con ruido.
- Diferencia grande entre conjuntos: el WER en Public Gold (37,40 %) es muy superior al de Selaou (~14 %), lo que sugiere sensibilidad a la variabilidad de dominio, calidad de audio y mezcla de fuentes.
- Cobertura lingüística limitada: solo bretón y francés; no está pensado para otros idiomas ni para traducción.
- Dependencia del prompt para dialectos: el mejor resultado en vannetais requiere pasar el prompt "Gwenedeg"; sin él el WER empeora (13,28 % frente a 12,50 %).
- Licencia MIT: permisiva para uso comercial, pero el modelo base whisper-large-v3-turbo también es MIT, por lo que no hay restricciones adicionales conocidas.
- No apto para tareas fuera de ASR: no genera texto libre, no hace razonamiento ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/komz-max-v0.5
- Versión recomendada: https://huggingface.co/Synapsr/komz-max-v1.1
- Versión flagship v1: https://huggingface.co/Synapsr/komz-max-v1
- Versión base v0.4: https://huggingface.co/Synapsr/komz-max-v0.4
- Colección Komz: https://huggingface.co/collections/Synapsr/komz-breton-speech-to-text-6b12d00fc342c49b1d325f03
- Sitio del proyecto: https://komz.synapsr.io
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
