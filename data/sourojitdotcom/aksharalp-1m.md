# sourojitdotcom/AksharaLP-1M

## Resumen

AksharaLP-1M es un modelo minúsculo de transliteración de hindi romanizado (escrito con letras latinas, estilo QWERTY) a escritura devanagari. Lo desarrolla el autor independiente sourojitdotcom y forma parte de la familia AksharaLP de modelos de transliteración "tiny". No es un modelo de traducción: cambia la escritura, no el idioma. Su relevancia radica en que resuelve un problema cotidiano muy concreto (escribir hindi en un teclado latino) con un paquete de 4,53 MB que se ejecuta íntegramente en el navegador, sin servidor ni GPU.

La arquitectura es un transformer de caracteres de 989K parámetros (etiquetado como "1M") con pesos de 4 bits, acompañado de un reranker y un runtime en JavaScript. Se distribuye en dos capas: un núcleo de 0,57 MB que funciona por sí solo y un paquete de diccionario de 3,97 MB (lexicón de 1,5 millones de palabras y modelo de lenguaje de frases) que el runtime descarga en el primer uso y cachea. El contexto y el tamaño están deliberadamente minimizados para priorizar la latencia y el despliegue offline.

El modelo se entrena sobre Aksharantar e IndicCorpV2 y declara resultados competitivos frente a IndicXlit en precisión top-1 a nivel de palabra, con un tamaño entre 5 y 47 veces menor. Existe una versión posterior, AksharaLP-1M-v2, que el autor recomienda por defecto; esta ficha describe la v1, mantenida por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de caracteres (core) + reranker y modelo de lenguaje de frases (paquete de diccionario) |
| Parametros totales | 989K (core) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (orientado a palabras y frases cortas) |
| Tipos de cuantizacion | Pesos de 4 bits en el core; paquete de diccionario comprimido (gzip) |
| Idiomas soportados | Hindi (hi) y inglés (en) como origen de la romanizacion; salida en devanagari |
| Licencia | Apache-2.0 |
| Formato de pesos | Runtime propio en JavaScript; no se indican safetensors ni GGUF |

## Arquitectura y entrenamiento

El núcleo es un transformer de caracteres de 989K parámetros con pesos cuantizados a 4 bits, pensado para ejecutarse en un Web Worker dentro de la pestaña del navegador. Sobre él se apoya un reranker y un modelo de lenguaje de frases incluidos en el paquete de diccionario (lexicón de 1,5 millones de palabras), que el runtime recupera en el primer uso y almacena en caché. El conjunto completo ocupa 4,53 MB comprimido en gzip (8,69 MB en disco).

Los datos de entrenamiento declarados son ai4bharat/Aksharantar e ai4bharat/IndicCorpV2. No se especifica en la información disponible el número de tokens, la composición exacta del dataset ni si hubo fases de RLHF o DPO; tampoco se detallan innovaciones de decodificación más allá del esquema de reranking sobre candidatos del core. El modelo está diseñado para transliterar palabra a palabra y a nivel de frase, no para generación libre de texto.

## Capacidades

- Transliteración de hindi romanizado a devanagari a nivel de palabra y de frase.
- Manejo de contexto de frase: convierte "kal meeting hai, kaise ho?" en "कल मीटिंग है, कैसे हो?".
- Reranking de candidatos mediante diccionario y modelo de lenguaje de frases para desambiguar grafías.
- Ejecución 100% offline en el navegador, sin servidor ni GPU.
- Integración como método de entrada (input method) o teclado para escritura en hindi.
- Soporte de romanizaciones informales y de estilo chat (mejorado en la v2).
- No realiza traducción entre idiomas; no se documentan tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Teclado o método de entrada en el navegador: el modelo se integra en un Web Worker y convierte lo que el usuario escribe en letras latinas a devanagari en tiempo real, con una latencia p50 declarada de 219,7 ms por palabra en el navegador.
- Aplicaciones web offline: al pesar 4,53 MB y no requerir servidor, puede empaquetarse en una PWA o extensión para escribir hindi sin conexión.
- Formularios y chats en hindi: normaliza entradas de usuario escritas en romanización informal ("kaise ho", "nhi", "bht") a devanagari antes de almacenarlas o procesarlas.
- Preprocesamiento de corpus: convierte texto romanizado de redes sociales o mensajería a devanagari para alimentar pipelines de NLP en hindi.
- Herramientas educativas: ayuda a aprendices de hindi a ver la forma correcta en devanagari de lo que escriben en caracteres latinos.
- Accesibilidad y localización: permite a usuarios sin teclado devanagari introducir texto hindi en dispositivos de gama baja o navegadores restringidos.
- Anotación lingüística: genera candidatos top-3 y top-8 para revisión humana en tareas de normalización de transliteraciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Transliteracion palabra (romanizado → devanagari) | Aksharantar (Hindi, test) | Top-1 accuracy | 70,37 % |
| Transliteracion palabra | Aksharantar (Hindi, test) | Top-3 accuracy | 87,66 % |
| Transliteracion palabra | Aksharantar (Hindi, test) | Top-8 accuracy | 92,79 % |
| Transliteracion frase | Dakshina (Hindi, test) | Word accuracy | 87,55 % |
| Transliteracion frase | Dakshina (Hindi, test) | Sentence exact match | 21,66 % |
| Transliteracion frase | Dakshina (Hindi, test) | CER | 4,81 % |

El autor compara el top-1 en Aksharantar con IndicXlit: 70,37 % frente a 59,16 % del modelo y 69,33 % del paquete completo con diccionario de rescoring. Indica además una latencia p50 de 219,7 ms por palabra en navegador para la v1.

## Requisitos de hardware

- Inferencia en CPU del navegador; no requiere GPU ni VRAM dedicada.
- Huella de memoria mínima: núcleo de 0,57 MB y paquete completo de 4,53 MB comprimido (8,69 MB en disco).
- Cabe en cualquier dispositivo con un navegador moderno, incluidos móviles de gama baja.
- Despliegue mediante el runtime JavaScript propio del proyecto y un Web Worker; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia declarada: 219,7 ms por palabra (p50) en navegador para la v1; el throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 Aksharantar | Licencia | Despliegue |
|---|---|---|---|---|---|
| AksharaLP-1M | 989K | no disponible | 70,37 % | Apache-2.0 | Navegador, offline |
| IndicXlit (modelo) | No disponible (pesos ~5× mayores) | no disponible | 59,16 % | No disponible en la informacion | Servidor |
| IndicXlit (paquete con diccionario) | No disponible (~47× mayor) | no disponible | 69,33 % | No disponible en la informacion | Servidor |
| AksharaLP-1M-v2 | 989K | no disponible | 70,04 % | Apache-2.0 | Navegador, offline |

## Limitaciones y advertencias

- No es un modelo de traducción: solo cambia la escritura; no interpreta ni traduce el significado.
- La precisión top-1 a nivel de palabra (70,37 %) implica que cerca de tres de cada diez palabras pueden requerir corrección o selección entre candidatos.
- El exact match a nivel de frase es bajo (21,66 % en Dakshina), por lo que frases completas rara vez coinciden exactamente.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- La v1 rinde peor que la v2 en romanizaciones informales de estilo chat (80,16 % frente a 91,54 % de precisión de palabra en 480 frases reservadas); el autor recomienda la v2 salvo que prime el tamaño reducido.
- No se documentan sesgos específicos ni evaluación de alucinación; al ser un modelo de transliteración, el riesgo se limita a grafías incorrectas.
- La licencia Apache-2.0 permite uso comercial, pero no se detallan garantías ni condiciones adicionales sobre los datos de entrenamiento.
- El contexto máximo y el comportamiento con entradas largas no están especificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sourojitdotcom/AksharaLP-1M
- Version v2: https://huggingface.co/sourojitdotcom/AksharaLP-1M-v2
- Demo en vivo (v1): https://huggingface.co/spaces/sourojitdotcom/AksharaLP-demo
- Demo en vivo (v2): https://huggingface.co/spaces/sourojitdotcom/AksharaLP-v2-demo
- Dataset Aksharantar: https://huggingface.co/datasets/ai4bharat/Aksharantar
- Dataset IndicCorpV2: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
- Dataset Dakshina: https://huggingface.co/datasets/google/dakshina
- Fuente Ethnologue 200: https://www.ethnologue.com/insights/ethnologue200/
