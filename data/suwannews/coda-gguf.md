# suwannews/CODA-GGUF

## Resumen

CODA-GGUF es la distribucion en formato GGUF de Sphinx, el modelo de chat de Corea del Sur desarrollado por CODA (Clever Office Desking Assistant) que responde como "Sphinx" en trycoda.kr. Con solo 8,86 millones de parametros, es un transformer decoder estilo GPT-2 pensado para conversacion casual en coreano y para ejecutarse en CPU sin necesidad de GPU. Su relevancia estriba en que demuestra que un modelo conversacional de un solo digito de millones de parametros puede empaquetarse como un unico fichero GGUF y desplegarse directamente con Ollama o LM Studio mediante una plantilla de chat preconfigurada.

El modelo es una version local reducida del motor CODA: no incluye recuperacion de evidencia, saludos fijos ni verificacion de respuestas, por lo que sus respuestas son breves y pueden ser genericas o desviarse del tema. Su ventana de contexto es muy limitada, de solo 256 tokens, lo que restringe las conversaciones a intercambios cortos. La licencia es LGPL-2.1 y el unico idioma soportado es el coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 (implementacion `gpt2` de llama.cpp): embeddings posicionales aprendidos, pre-LayerNorm, tanh GELU |
| Parametros totales | 8,86 M (8.961.792 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | F16 en el fichero publicado (17,5 MB); el formato GGUF permite otras cuantizaciones generadas por el usuario |
| Idiomas soportados | Coreano (ko); mensajes en otros idiomas reciben una respuesta fija de rechazo |
| Licencia | LGPL-2.1 |
| Formato de pesos | GGUF (`coda-sphinx-f16.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder clasico en estilo GPT-2 con 6 capas, dimension de modelo 192, 6 cabezas de atencion y una red feed-forward de dimension 768. El tokenizador es SentencePiece BPE con 16.000 piezas entrenado sobre noticias coreanas, al que se anadieron dos tokens fijos de respuesta y 256 tokens de byte (`<0xXX>`) para proporcionar respaldo de bytes en llama.cpp, necesario para caracteres fuera del vocabulario como saltos de linea, emojis o hanja poco frecuentes.

Se entreno desde cero con el motor C++ propio de CODA sobre pares de conversacion casual en coreano y frases del corpus de CODA, y posteriormente se ajusto brevemente para producir la respuesta fija ante entradas en otros idiomas. La conversion a GGUF se realizo con `coda_cpp/tools/export_gguf.py` y se verifico frente a una referencia en NumPy de los pesos originales. Los datos de afinado del fallback multilingue provinieron de Tatoeba (CC BY 2.0 FR), corpuses de traduccion de CODA (WikiMatrix, MultiParaCrawl) y frases de chat escritas a mano. La plantilla de chat usa el formato `<s>사용자: {question} CODA: {answer}</s>`, con los turnos unidos por espacios en lugar de saltos de linea porque el entrenamiento normalizo los saltos a espacios.

## Capacidades

- Generacion de texto conversacional en coreano, con respuestas breves orientadas a charla casual.
- Rechazo controlado de entradas en otros idiomas: responde con una frase fija en ingles o en aleman segun corresponda (las demas lenguas probadas reciben la respuesta inglesa).
- Manejo de mensajes en coreano mezclados con palabras en ingles (por ejemplo, "AI가 뭐야?").
- Compatible con los endpoints de API de Ollama y LM Studio (API compatible con OpenAI en `http://localhost:1234/v1/chat/completions`).
- No soporta system prompt; el modelo no fue entrenado con uno y LM Studio lo antepone al primer mensaje.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Chat conversacional en coreano local y sin GPU: el modelo se ejecuta en CPU con `ollama run hf.co/suwannews/CODA-GGUF` y ocupa unos 17,5 MB en F16, por lo que es adecuado para prototipos de asistente coreano en portatiles o dispositivos sin aceleracion.
- Demostraciones y pruebas de integracion del motor CODA: al ser una exportacion directa del checkpoint de CODA, sirve para validar el pipeline de conversion `.coda` a GGUF y comparar salidas codiciosas contra la referencia.
- Pruebas de evaluacion de modelos pequenos en coreano: con 8,86 M de parametros y 256 tokens de contexto es un caso de estudio util para medir calidad conversacional en regimen de recursos minimos.
- Validacion de plantillas de chat y ajustes de muestreo en Ollama y LM Studio: el repositorio incluye `Modelfile` y parametros (`temperature 0.8`, `top-k 40`, `top-p 0.95`, penalizacion de repeticion 1,15 sobre los ultimos 64 tokens, maximo 96 tokens nuevos) utiles como plantilla de despliegue.
- Pruebas de robustez ante entradas multilingues: el comportamiento de fallback fijo en ingles y aleman permite verificar el manejo de conmutacion de idioma en entornos chat de produccion.
- Entorno de investigacion sobre tokenizacion BPE para coreano: el tokenizador SentencePiece de 16.000 piezas entrenado con noticias coreanas y su extension con tokens de byte sirve como referencia para estudiar fallback de bytes en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ocupa 17,5 MB en F16 y se ejecuta en CPU.
- GPU recomendadas: ninguna (el autor indica que funciona en CPU). Cualquier GPU consumer, como RTX 4090, RTX 3060 o incluso integradas, puede alojarlo sobradamente si se desea acelerar.
- Cabe en cualquier equipo con CPU moderna y unos pocos cientos de MB de RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/suwannews/CODA-GGUF`), LM Studio (`lms load coda --context-length 256`), llama.cpp y, mediante GGUF generico, aplicaciones compatibles con llama.cpp.
- Latencia y throughput: no se publican cifras, aunque el autor recomienda `num_thread 1` en Ollama porque repartir el modelo entre hilos lo hace mas lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| CODA-GGUF (Sphinx) | 8,86 M | 256 tokens | Coreano | LGPL-2.1 | GGUF (Ollama, LM Studio, llama.cpp) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre modelos de la misma categoria y tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Solo habla coreano; las respuestas con contenido factico no son fiables y el autor advierte que no debe utilizarse como fuente de informacion. Las respuestas basadas en evidencia de CODA provienen del motor de recuperacion, no de este modelo.
- Sin el resto del sistema CODA (recuperacion de evidencia, saludos fijos, buscador entrenado de preguntas y respuestas y verificacion), las respuestas son cortas y pueden ser genericas o fuera de tema (ejemplo del autor: "잠이 안 와요" recibe "잘 하세요.").
- Contexto de 256 tokens: las conversaciones mas largas se recortan desde el principio y se pierde el historial inicial.
- Sin soporte de system prompt; cualquier system prompt que anada LM Studio se antepone al primer mensaje sin que el modelo lo haya aprendido.
- El fallback multilingue puede responder en ingles en lugar de aleman (o al reves) en entradas muy cortas o ambiguas; los alfabetos no cubiertos por el afinado, como el cirilico, pueden recibir una respuesta normal en coreano.
- Riesgo de alucinacion alto dada la ausencia de conocimiento factual y el tamano del modelo.
- Sesgos: no se han documentado sesgos especificos en la informacion disponible, pero el tokenizador y el corpus de entrenamiento se basan en noticias coreanas, lo que puede sesgar el registro.
- Licencia LGPL-2.1: es una licencia copyleft debil, por lo que conviene revisar las obligaciones de distribucion si se integra en un producto comercial cerrado.
- Los textos generados deben etiquetarse como generados por IA segun la legislacion coreana citada por el autor (Framework Act on the Development of Artificial Intelligence).

## Enlaces

- Modelo GGUF: https://huggingface.co/suwannews/CODA-GGUF
- Repositorio CODA en Hugging Face: https://huggingface.co/suwannews/CODA
- Codigo fuente CODA en GitHub: https://github.com/tongjookim/CODA
- Documento de etica de CODA: https://huggingface.co/suwannews/CODA/blob/main/ETHICS.md
- Servicio en linea: https://trycoda.kr
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Tatoeba (datos del fallback): https://tatoeba.org
