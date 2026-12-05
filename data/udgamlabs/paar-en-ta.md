# udgamlabs/Paar-en-ta

## Resumen

Paar English → Tamil es un modelo de traducción automática neuronal especializado en la dirección inglés-tamil, desarrollado por Udgam Labs. Se trata de un modelo Marian (arquitectura transformer encoder-decoder) de tan solo 17,17 millones de parámetros, destilado a partir de IndicTrans2 dist-200M, que traduce frases en inglés a tamil con una calidad competitiva frente a modelos mucho más grandes. Su principal atractivo es la eficiencia extrema: el archivo int8 ocupa 17,7 MB (20,0 MB con vocabulario) y funciona sin conexión en una CPU convencional, con unos 30 ms por frase en un solo núcleo de un Mac mini, o directamente en el navegador mediante transformers.js.

El modelo forma parte de una familia de doce pares inglés-lengua índica (hindi, bengalí, maratí, telugu, tamil, guyaratí, urdu, canarés, malabar, panyabí, oriya y asamés) publicados por el mismo autor. Está pensado para escenarios de despliegue en el borde: aplicaciones web sin backend, dispositivos de bajos recursos, extensiones de navegador y sistemas con requisitos estrictos de privacidad donde enviar texto a un servidor no es una opción. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

La relevancia actual del modelo reside en su relación calidad-tamaño: con 17,3M de parámetros iguala a indicMT (153,8M) en FLORES+ y supera en eficiencia a alternativas como el modelo offline de Firefox (31,6 MB), que le saca 2,81 chrF++ en texto periodístico pero es 1,6 veces más grande. Es un ejemplo de destilación bien ejecutada aplicada a traducción de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 17.170.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 127 piezas de SentencePiece por entrada (truncado); max_new_tokens 200 en generación |
| Tipos de cuantizacion | fp32 (pesos originales), int8 (CTranslate2 y ONNX) |
| Idiomas soportados | inglés (en), tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, CTranslate2 (ct2-int8) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática, con tokenización SentencePiece. Cuenta con 17,17 millones de parámetros en total, lo que lo sitúa en la categoría de modelos ultraligeros. El contexto de entrada está limitado a 127 piezas de SentencePiece, por lo que el autor recomienda dividir párrafos en frases antes de traducir; la generación se limita a 200 tokens nuevos.

El entrenamiento se basa en destilación: el modelo aprendió a partir de frases en inglés que IndicTrans2 dist-200M (211,8M de parámetros) había traducido al tamil, usando el dataset ai4bharat/IndicCorpV2 como fuente de datos. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO (poco habituales en traducción automática). La innovación técnica principal no es arquitectónica sino de eficiencia: la destilación permite obtener un modelo 12 veces más pequeño que el profesor con una calidad en FLORES+ prácticamente idéntica a indicMT, que es 8,5 veces mayor en descarga.

## Capacidades

- Traducción de texto inglés → tamil, una frase por entrada, con salida en escritura tamil.
- Ejecución offline en CPU: unos 30 ms por frase en un núcleo de Mac mini según el autor.
- Ejecución en navegador mediante transformers.js con el build ONNX int8 (28,9 MB descargados una vez).
- Despliegue con CTranslate2 int8 para inferencia rápida en CPU.
- Compatible con la librería transformers (MarianMTModel / MarianTokenizer).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Multilingüe limitado estrictamente al par inglés-tamil; no traduce desde o hacia otras lenguas.
- Decodificación greedy evaluada; búsqueda por haz (beam search) no probada por el autor.

## Casos de uso

- Traducción en el navegador sin backend: una extensión o aplicación web puede traducir texto inglés a tamil localmente con transformers.js, sin enviar datos a ningún servidor, lo que es adecuado para contenido sensible o usuarios con conectividad limitada.
- Atención al cliente en tamil: integrado en un chatbot o sistema de tickets, el modelo traduce respuestas y consultas en tiempo real en CPU de bajo coste, con latencia de decenas de milisegundos por frase.
- Traducción de documentación técnica y mensajes de interfaz: al ser un modelo pequeño y determinista con decodificación greedy, encaja en pipelines de localización por frases donde se traducen cadenas cortas de forma masiva.
- Aplicaciones móviles o de escritorio offline: el tamaño int8 de 17,7 MB permite empaquetar el modelo dentro de una app sin dependencias de red, útil en zonas con conectividad intermitente.
- Procesamiento por lotes en servidores sin GPU: con CTranslate2 int8 se pueden traducir grandes volúmenes de frases en CPU, reduciendo costes frente a modelos de cientos de millones de parámetros.
- Filtrado y moderación de contenido multilingüe: traducción rápida de mensajes en inglés a tamil para revisión humana o clasificación posterior en flujos de moderación.
- Prototipado e investigación en traducción de bajos recursos: sirve como línea base ligera para experimentos de destilación o evaluación de calidad en pares inglés-lengua índica.

## Benchmarks y rendimiento

Resultados en chrF++ (mayor es mejor), medición del autor entre el 3 y el 16 de noviembre de 2026, con el mismo conjunto de frases para todos los sistemas. Diferencias pareadas con 1.000 remuestreos bootstrap e intervalo de confianza al 95%.

| Conjunto de prueba (frases) | Paar (17,3M) | indicMT (153,8M) | IndicTrans2 dist-200M (211,8M) | Modelo offline de Firefox (31,6 MB) |
|---|---:|---:|---:|---:|
| FLORES+ devtest (1.012) | 53,86 | 53,95 (-0,08 [-0,55, +0,41]) | 56,67 | 56,67 (-2,81 [-3,24, -2,37]) |
| IN22-Conv | no disponible (dato truncado en la información) | no disponible | no disponible | no disponible |

Notas del autor: el build CTranslate2 int8 queda a 0,07 chrF++ de los pesos fp32 en FLORES+ y el 75% de sus traducciones son idénticas palabra por palabra; el build ONNX int8 está a 0,02 chrF++ de fp32 en ambos conjuntos. La comparación con Firefox re-ejecutada sobre int8 da el mismo resultado. No se han publicado resultados completos de IN22-Conv en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para CPU. En fp32 ocupa aproximadamente 69 MB de memoria; en int8, unos 17,7 MB (20,0 MB con vocabulario).
- GPU recomendadas: no aplica; cualquier GPU moderna puede ejecutarlo, pero no es necesario.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos; también en el navegador.
- Opciones de despliegue: transformers (PyTorch), CTranslate2 (int8 en CPU), ONNX Runtime / transformers.js (navegador y Node), y potencialmente llama.cpp no aplica (no es un modelo GGUF).
- Latencia: aproximadamente 30 ms por frase en un núcleo de Mac mini (según el autor); throughput no especificado para otros hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | chrF++ FLORES+ | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Paar English → Tamil | 17,3M | 127 piezas | 53,86 | Apache 2.0 | Hugging Face, GitHub, demo en Spaces |
| indicMT | 153,8M | no disponible | 53,95 | no disponible | no disponible |
| IndicTrans2 dist-200M | 211,8M | no disponible | 56,67 | no disponible | no disponible |
| Modelo offline de Firefox | 31,6 MB (parámetros no disponibles) | no disponible | 56,67 | no disponible | integrado en Firefox |

Paar destaca por ser el más pequeño de la comparativa y por igualar a indicMT en FLORES+ pese a ser 8,5 veces menor en descarga. Frente a IndicTrans2 y Firefox pierde entre 2,8 y 2,8 chrF++ en texto periodístico, pero gana en eficiencia y portabilidad.

## Limitaciones y advertencias

- Solo traduce inglés → tamil; no soporta la dirección inversa ni otros idiomas.
- Entrada limitada a 127 piezas de SentencePiece; hay que dividir párrafos en frases y las frases largas se truncan.
- Calidad inferior a modelos mayores en texto periodístico (FLORES+): 2,81 chrF++ por debajo del modelo de Firefox y de IndicTrans2.
- En conversación cotidiana (IN22-Conv) queda 0,98 chrF++ por debajo de Firefox y 2,02 por debajo de indicMT, según el autor.
- Los ejemplos de la model card son salidas sin editar y no han sido revisados por un hablante nativo; pueden contener errores.
- Riesgo de alucinación y de traducciones literales en frases ambiguas o con jerga; el modelo es pequeño y no tiene conocimiento del mundo extenso.
- Sesgos: al entrenarse sobre IndicCorpV2 y salidas de IndicTrans2, puede heredar sesgos de dominio y de registro de esos datos; no se documentan evaluaciones de sesgo.
- Decodificación greedy es la única evaluada; beam search no fue probado y su comportamiento es incierto.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre calidad en dominios especializados (legal, médico, técnico).
- No apto para traducción de documentos largos sin segmentación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/Paar-en-ta
- Demo en el navegador (Space): https://huggingface.co/spaces/udgamlabs/Paar
- Código y receta de fine-tuning en GitHub: https://github.com/udgamlabs/paar
- Página del modelo en Udgam Labs: https://udgamlabs.com/models/paar
- Dataset IndicCorpV2: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
- Paper de referencia (arXiv:2305.16307): https://arxiv.org/abs/2305.16307
- Modelos hermanos de la familia Paar (enlaces en la model card): https://huggingface.co/udgamlabs/Paar-en-hi, https://huggingface.co/udgamlabs/Paar-en-bn, https://huggingface.co/udgamlabs/Paar-en-mr, https://huggingface.co/udgamlabs/Paar-en-te, https://huggingface.co/udgamlabs/Paar-en-gu, https://huggingface.co/udgamlabs/Paar-en-ur, https://huggingface.co/udgamlabs/Paar-en-kn, https://huggingface.co/udgamlabs/Paar-en-ml, https://huggingface.co/udgamlabs/Paar-en-pa, https://huggingface.co/udgamlabs/Paar-en-or, https://huggingface.co/udgamlabs/Paar-en-as
