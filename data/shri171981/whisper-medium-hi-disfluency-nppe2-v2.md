# shri171981/whisper-medium-hi-disfluency-nppe2-v2

## Resumen

whisper-medium-hi-disfluency-nppe2-v2 es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-medium, publicado por el usuario shri171981 en Hugging Face. Su particularidad es que no transcribe el habla limpia, sino que produce transcripciones verbatim (literales) en hindi que conservan las disfluencias del hablante: muletillas como हम्म, अ o हां, repeticiones y falsos arranques. El modelo se entrenó especificamente para la tarea de restauracion de disfluencias de la competicion de Kaggle IITM BS Deep Learning Practice NPPE-2.

Arquitectonicamente es un transformer encoder-decoder de tipo Whisper, con 763.857.920 parametros (aproximadamente 764 millones), heredado de la version medium de OpenAI. El repositorio ocupa 1,5 GB y los pesos se distribuyen en formato safetensors. Su idioma de trabajo es unicamente el hindi (codigo hi).

Es un modelo muy especializado y de nicho: no esta pensado como ASR generalista, sino como componente de un pipeline de dos etapas en el que se insertan muletillas en una transcripcion limpia solo cuando este modelo y su companero v2 coinciden. Su relevancia practica es limitada fuera de ese contexto, pero resulta un ejemplo claro de ajuste fino para preservar informacion paralinguistica en la transcripcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 763.857.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper medium: ventana de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-medium, un transformer encoder-decoder entrenado originalmente por OpenAI para ASR multilingue y traduccion de voz. El ajuste fino conserva esa arquitectura y modifica los pesos para una tarea concreta: la generacion de transcripciones verbatim con disfluencias en hindi. No se documentan cambios estructurales en la model card.

El entrenamiento se realizo sobre los 900 clips de audio de la competicion de Kaggle "Automatic Disfluency Restoration" del curso IITM BS Deep Learning Practice (NPPE-2). Segun la model card, los identificadores se leen como cadenas de texto para que los ids con ceros iniciales encuentren correctamente su audio. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO; en un ajuste fino de ASR supervisado esto ultimo es poco probable, pero no hay confirmacion en la informacion disponible.

La innovacion tecnica destacable no esta en la arquitectura sino en el uso: el modelo se emplea junto con otro modelo v2 del mismo autor para insertar muletillas en los huecos de una transcripcion limpia dada, unicamente en las posiciones donde ambos modelos coinciden. Este esquema de consenso entre dos modelos reduce falsos positivos en la restauracion de disfluencias.

## Capacidades

- Reconocimiento automatico del habla en hindi con salida verbatim, conservando muletillas y disfluencias.
- Insercion de muletillas (हम्म, अ, हां) en transcripciones limpias dentro de un pipeline de consenso entre dos modelos.
- Transcripcion de audio de hasta 30 segundos por ventana, segun la arquitectura Whisper subyacente.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al hindi; no se declaran otros idiomas.
- No se documentan modos especiales como thinking, vision o audio de entrada mas alla del propio audio ASR.

## Casos de uso

- Restauracion de disfluencias en corpus de habla hindi: dado un audio y una transcripcion limpia, el modelo identifica donde el hablante emitio muletillas y permite reinsertarlas, util para construir datasets de habla espontanea realista.
- Investigacion en lingüistica de corpus: permite estudiar patrones de disfluencia en hindi a partir de transcripciones que preservan la forma real del habla en lugar de normalizarla.
- Entrenamiento de sistemas de ASR verbatim: las transcripciones generadas pueden servir como datos de referencia para entrenar otros modelos que necesiten conservar disfluencias.
- Evaluacion de sistemas de reconocimiento de habla: sirve como referencia para medir cuanto se pierde al normalizar el habla en pipelines de transcripcion automatica.
- Generacion de datos sinteticos de habla espontanea: combinado con un TTS, las transcripciones con muletillas permiten construir pares audio-texto mas naturales para aumentar datasets.
- Prototipos de transcripcion para investigacion academica en hindi: al ser un modelo pequeno (764 M parametros) y con licencia Apache 2.0, es facil de desplegar en entornos de laboratorio para experimentos acotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3 GB solo para pesos, mas memoria para activaciones y buffers de audio.
- VRAM estimada en fp16/bf16: en torno a 1,5-2 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 6-8 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior puede ejecutar el modelo con holgura. En entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 6 GB o mas de VRAM.
- Opciones de despliegue: transformers (pipeline de ASR), vLLM no aplica de forma estandar para Whisper, llama.cpp no soporta arquitectura Whisper de forma nativa; alternativas habituales son faster-whisper y whisper.cpp, aunque la compatibilidad con este ajuste fino concreto no esta documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| whisper-medium-hi-disfluency-nppe2-v2 | 763.857.920 | ventana de 30 s de audio | hi | apache-2.0 | Ajuste fino para disfluencias en hindi |
| openai/whisper-medium | 769 M (aprox.) | ventana de 30 s de audio | multilingue (99 idiomas) | apache-2.0 | Modelo base; transcribe habla limpia, no preserva disfluencias |
| openai/whisper-small | 244 M (aprox.) | ventana de 30 s de audio | multilingue | apache-2.0 | Alternativa mas ligera, menor precision en hindi |
| openai/whisper-large-v3 | 1.550 M (aprox.) | ventana de 30 s de audio | multilingue | apache-2.0 | Mayor calidad ASR general, pero no especializado en disfluencias |

La comparacion directa con alternativas especializadas en restauracion de disfluencias en hindi no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: entrenado sobre solo 900 clips de una competicion academica, por lo que su generalizacion a otros dominios, acentos o condiciones acusticas es incierta.
- Idioma unico: solo soporta hindi; no debe usarse para otros idiomas.
- Dependencia de pipeline: su uso previsto requiere un segundo modelo v2 y un esquema de consenso; usarlo de forma aislada puede producir inserciones de muletillas no deseadas.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto que no corresponde al audio, especialmente con ruido o audio fuera de dominio.
- Sesgos: no se documentan analisis de sesgos por genero, dialecto o clase social; al entrenarse con un corpus pequeno y especifico, los sesgos de ese corpus pueden propagarse.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la procedencia de los datos de entrenamiento antes de un uso en produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (WER, precision de insercion de muletillas) en la informacion disponible.
- Fecha de creacion futura en los metadatos (2026-11-29), lo que sugiere que los datos del repositorio pueden ser inconsistentes o que el modelo es muy reciente.

## Enlaces

- Hugging Face: https://huggingface.co/shri171981/whisper-medium-hi-disfluency-nppe2-v2
- Modelo base: https://huggingface.co/openai/whisper-medium
- Competicion de referencia (IITM BS Deep Learning Practice NPPE-2, Automatic Disfluency Restoration): no disponible enlace directo en la informacion proporcionada.
