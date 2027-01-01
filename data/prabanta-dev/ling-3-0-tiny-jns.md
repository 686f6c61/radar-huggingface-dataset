# prabanta-dev/Ling-3.0-tiny-JNS

## Resumen

Ling-3.0-tiny-JNS es una conversion al formato JNS del modelo Ling-3.0-tiny, desarrollado originalmente por Ant Group (inclusionAI) y redistribuido por el usuario prabanta-dev. El modelo es un transformer de tipo mixture-of-experts (MoE) con 128 expertos por capa, orientado a generacion de texto y pensado para inferencia local en CPU y GPU de consumo. Esta version concreta no introduce cambios en los pesos: se trata de una reescritura del archivo GGUF Q4_K_M publicado por inclusionAI al formato binario JNS que lee el motor de inferencia Janas-LLM, escrito en C.

El modelo resulta relevante para desarrolladores que trabajan con infraestructura de inferencia local heterogenea (CPU, GPU y NPU) y que necesitan ejecutar un MoE de gran numero de parametros con un presupuesto de memoria reducido gracias a que el motor mantiene los expertos en disco y lee tan solo los que activa cada texto. El repositorio tiene un tamano de 4,8 GB y la licencia declarada es MIT.

La arquitectura combina 24 capas, de las cuales 18 son recurrentes (Gated DeltaNet con decaimiento por dimension de clave) y 6 son capas de atencion cuyas claves y valores provienen de un vector latente. La compatibilidad esta limitada a una compilacion de la rama `develop` de Janas hasta la siguiente release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (`bailingmoe3`): 128 expertos por capa en 8 grupos, 8 expertos activos de 4 grupos, con una primera capa densa; 18 de 24 capas recurrentes (Gated DeltaNet) y 6 de atencion con KV latentes |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 8 de 128 expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); pesos almacenados en JNS |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | JNS (formato de Janas-LLM); convertido desde GGUF Q4_K_M |

## Arquitectura y entrenamiento

Ling-3.0-tiny emplea una arquitectura MoE de 24 capas con 128 expertos por capa organizados en 8 grupos; cada token activa 8 expertos pertenecientes a 4 grupos, tras una primera capa densa. De las 24 capas, 18 son recurrentes mediante Gated DeltaNet con un decaimiento asociado a la dimension de la clave, y las 6 restantes son capas de atencion en las que las claves y los valores se derivan de un vector latente. El identificador de arquitectura que lee Janas-LLM es `bailingmoe3`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron etapas de RLHF o DPO. Respecto a esta distribucion concreta, no se ha reentrenado ni podado nada: el archivo es el GGUF cuantizado Q4_K_M de los autores originales, reescrito por `gguf2jns` en el orden en que Janas-LLM lo lee y conservando los metadatos. La innovacion practica del motor es que mantiene los expertos en disco y carga solo los que necesita cada texto.

## Capacidades

- Generacion de texto autoregresiva en el pipeline `text-generation`.
- Razonamiento bajo peticion y en la propia notacion del modelo.
- Llamada a herramientas (tool calling) en la notacion propia del modelo.
- Plantilla de chat propia, renderizada por el interprete de Janas-LLM de forma equivalente a Jinja2 (verificado en 36 de 36 conversaciones).
- Tokenizador verificado contra llama.cpp en conversaciones, en texto con nueve sistemas de escritura, emoji, secuencias de espacios y en texto con marcas combinantes, joiners y contracciones (2.114 de 2.114 tokens).
- Inferencia local en CPU, GPU y NPU (Intel Core Ultra 9 185H, Arc GPU, AI Boost NPU).
- Soporte de contexto conversacional multiuso dentro de los limites del modelo (no se documenta la longitud maxima).
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en portatiles y equipos de sobremesa: el modelo se distribuye en un unico archivo JNS de 4,83 GB con cuantizacion Q4_K_M, disenable en un equipo con 8 GB de RAM o VRAM y ejecutable con Janas-LLM, sin dependencias de servicios en la nube.
- Asistentes conversacionales en CPU: el motor esta disenado para ordenadores sin GPU; la propia model card documenta la ejecucion mediante CPU, GPU y NPU. Resulta adecuado para entornos de desarrollo y pruebas sin aceleracion dedicada.
- Automatizacion con tool calling: el modelo soporta llamadas a herramientas en su propia notacion, lo que permite implementar agentes sencillos que consulten APIs internas o ejecuten acciones sobre ficheros y comandos, siempre que el motor de orquestacion respete la plantilla de chat.
- Prototipado de agentes multi-paso: el razonamiento bajo peticion y el tool calling permiten construir pipelines con varios pasos donde el modelo decide que herramienta invocar antes de emitir la respuesta final; es util en entornos de investigacion con hardware limitado.
- Investigacion y desarrollo del propio motor Janas: al ser una conversion verificada contra llama.cpp (297 de 300 posiciones coinciden en token mas probable sobre una conversacion de 300 tokens), sirve como material de referencia para validar implementaciones de cuantizacion y de decodificacion en motores alternativos.
- Despliegue en entornos con memoria restringida: como el motor mantiene los expertos en disco y carga solo los activos, el modelo puede correr en maquinas con memoria limitada frente a los parametros totales del MoE; es util para evaluar modelos de gran tamano en infraestructura modesta.
- Analisis offline de textos con requisitos de privacidad: la ejecucion completamente local evita enviar datos a terceros; encaja en tareas de resumen o clasificacion de documentos internos donde la salida del modelo no necesite precision absoluta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente documenta una verificacion de equivalencia numerica frente a llama.cpp sobre los logits del mismo archivo GGUF, sin mediciones de velocidad ni de calidad:

| Dispositivo (Intel Core Ultra 9 185H, Arc GPU, AI Boost NPU) | Token mas probable igual que llama.cpp |
|---|---:|
| CPU, token a token | 297 de 300 |
| CPU, bloques de 64 | 253 de 256 |
| GPU, bloques de 64 | 248 de 256 |
| GPU, pasada completa, bloques de 64 | 250 de 256 |
| GPU, pasada completa, token a token | 296 de 300 |
| GPU como tarjeta con memoria propia, token a token | 298 de 300 |
| NPU, 24 de 24 capas en FP16, bloques de 64 | 250 de 256 |
| GPU y NPU juntas, bloques de 64 | 254 de 256 |

En las tres posiciones divergentes de la CPU, los dos tokens mas probables de llama.cpp difieren en 0,15, 0,09 y 0,65 de logit. No se han medido cifras de velocidad para este modelo.

## Requisitos de hardware

- Tamano en disco: 4,83 GB para el archivo `ling-3.0-tiny-q4km.jns`. No se detalla el pico de memoria en inferencia.
- Cabe en GPU de consumo: la cuantizacion Q4_K_M de 4,83 GB permite cargarlo teoricamente en GPUs con 6-8 GB de VRAM, aunque la model card no documenta requisitos minimos; en todo caso el diseno de Janas-LLM esta orientado a inferencia en CPU.
- GPU con memoria propia: verificada en el hardware de referencia (Arc GPU del Intel Core Ultra 9 185H); el modelo no documenta resultados en A100, H100 ni RTX.
- NPU: verificada la ejecucion de las 24 capas completas en FP16 en la NPU AI Boost del Core Ultra 9 185H.
- Opciones de despliegue: Janas-LLM (rama `develop`); llama.cpp u otros motores no pueden leer directamente los archivos JNS, que solo los lee Janas-LLM.
- Latencia y throughput: no disponible; no se midieron cifras de velocidad.
- Requisito de compatibilidad: el modelo no funciona con Janas y Brebus en la release del 2026-12-28 ni con versiones anteriores; hace falta una compilacion de la rama `develop`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-JNS | no disponible | no disponible | Sin benchmarks; equivalencia de logits documentada frente a llama.cpp | MIT | JNS, solo Janas-LLM (rama develop) |
| Ling-3.0-tiny (inclusionAI) | no disponible | no disponible | Sin benchmarks en la informacion disponible | MIT | Safetensors y GGUF en Hugging Face |
| Ling-3.0-tiny-GGUF (inclusionAI) | no disponible | no disponible | Sin benchmarks en la informacion disponible | MIT | GGUF Q4_K_M (revision `01b850e2`), compatible con llama.cpp |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- El formato JNS solo lo lee Janas-LLM; no es compatible con llama.cpp, vLLM, Ollama ni TGI. Habria que usar el GGUF original si se necesita otro motor.
- Incompatible con la release actual de Janas y Brebus (2026-12-28) y con versiones anteriores: es necesario compilar la rama `develop`.
- No se ha medido velocidad ni latencia; el rendimiento en produccion es desconocido.
- No hay benchmarks publicados de calidad (MMLU, HumanEval, GSM8K, etc.), por lo que la capacidad del modelo no esta cuantificada frente a alternativas.
- El motor mantiene los expertos en disco y los lee bajo demanda; el patron de acceso a disco puede afectar a la latencia segun la longitud y variedad del texto.
- La longitud de contexto, los parametros totales y activos y los idiomas soportados no estan documentados en la informacion disponible.
- Riesgo de alucinacion y sesgos conocidos: no disponible; no se ha publicado informacion al respecto.
- Aunque la licencia declarada es MIT, los repositorios originales de inclusionAI no incluyen fichero de licencia propio; conviene revisar los terminos del repositorio base antes de un uso comercial.
- El modelo no ha sido reentrenado ni podado por el autor de la conversion; cualquier limitacion del modelo base se transfiere directamente.
- La verificacion de equivalencia con llama.cpp se limita a una conversacion de 300 tokens y a 256 tokens en bloques; no garantiza identidad numerica en todo tipo de entradas.

## Enlaces

- Modelo JNS: https://huggingface.co/prabanta-dev/Ling-3.0-tiny-JNS
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- GGUF original: https://huggingface.co/inclusionAI/Ling-3.0-tiny-GGUF
- Repositorio Janas (rama develop): https://github.com/prabanta-dev/janas/tree/develop
- Motor Janas-LLM: https://github.com/prabanta-dev/janas
