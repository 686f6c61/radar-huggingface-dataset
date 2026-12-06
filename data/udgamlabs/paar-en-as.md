# udgamlabs/Paar-en-as

## Resumen

Paar English → Assamese es un modelo de traducción automática neuronal especializado en la dirección inglés → asamés, desarrollado por Udgam Labs. Se trata de un modelo Marian de apenas 17,3 millones de parámetros (17.170.688 según los pesos safetensors), destilado a partir de IndicTrans2 dist-200M. Su propuesta de valor es clara: ofrecer traducción de calidad razonable en un paquete extremadamente pequeño (17,7 MB en int8, 19,7 MB con vocabulario) que funciona offline en CPU convencional e incluso en navegador mediante transformers.js.

El modelo forma parte de una familia de doce traductores inglés → lenguas índicas (hindi, bengalí, maratí, telugu, tamil, guyaratí, urdu, canarés, malabar, panyabí, odia y asamés) con la misma filosofía de diseño: modelos minúsculos, desplegables en entornos sin GPU y con latencia muy baja. Según la model card, traduce una frase en aproximadamente 34 ms en un solo núcleo de un Mac mini.

Es relevante porque cubre un hueco práctico: Firefox no dispone de modelo inglés → asamés y las alternativas de mayor calidad como indicMT (153,8M parámetros) o IndicTrans2 dist-200M (211,8M) exigen descargas de uno o dos órdenes de magnitud superiores. Paar sacrifica entre 1,5 y 2,1 puntos de chrF++ frente a indicMT a cambio de ser aproximadamente 8,6 veces más pequeño en descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, text2text-generation) |
| Parametros totales | 17.170.688 (17,3M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | entradas truncadas a 127 piezas SentencePiece; generación hasta 200 tokens |
| Tipos de cuantizacion | fp32 (pesos originales), int8 (CTranslate2 y ONNX) |
| Idiomas soportados | inglés (en) → asamés (as) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), CTranslate2 int8, ONNX int8 (transformers.js) |

## Arquitectura y entrenamiento

Paar es un modelo Marian estándar, la arquitectura encoder-decoder de traducción automática originalmente desarrollada por Microsoft y ampliamente adoptada en la familia Helsinki-NLP. Con 17,3M de parámetros se sitúa en la gama ultraligera, muy por debajo de los modelos de traducción multilingües habituales. Utiliza tokenización SentencePiece y decodificación greedy como configuración de referencia (la model card indica que beam search no fue evaluado).

El entrenamiento se basa en destilación: el modelo aprendió a partir de frases en inglés que IndicTrans2 dist-200M había traducido al asamés. El dataset citado en las etiquetas es ai4bharat/IndicCorpV2. La model card no detalla el número exacto de tokens de entrenamiento, la composición del corpus ni si hubo fases de ajuste fino adicionales. La innovación principal no es arquitectónica sino de empaquetado: se ofrecen builds optimizados para CTranslate2 int8 (que según la card iguala 0,00 chrF++ respecto a fp32 en FLORES+, con un 79% de traducciones idénticas palabra por palabra) y ONNX int8 para transformers.js (dentro de 0,07 chrF++ de fp32).

## Capacidades

- Traducción de texto inglés → asamés, una frase por entrada.
- Salida en escritura bengalí con caracteres específicos del asamés (ৰ, ৱ).
- Ejecución offline en CPU, sin GPU ni conexión a internet.
- Ejecución en navegador mediante transformers.js (build ONNX int8 de 28,8 MB descargados una sola vez).
- Integración con CTranslate2 para inferencia int8 de baja latencia.
- Conservación razonable de números: 93,4% en FLORES+ y 92,8% en IN22-Conv (frases cuyos números sobreviven íntegros).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es exclusivamente un traductor secuencial.

## Casos de uso

- Traducción de documentación técnica al asamés: el modelo procesa frase a frase documentación en inglés y genera versiones en asamés para equipos locales, con la ventaja de ejecutarse en servidores sin GPU.
- Traducción en el navegador para aplicaciones web: mediante transformers.js, una aplicación puede traducir contenido inglés → asamés del lado del cliente, sin enviar texto a servidores externos, lo que reduce latencia y preserva privacidad.
- Atención al cliente en asamés: integrado en un pipeline que segmenta mensajes por frases, permite responder a usuarios asameses a partir de plantillas o respuestas generadas en inglés, con 34 ms por frase en CPU.
- Traducción de correo y comunicaciones internas: un plugin de escritorio puede traducir correos del inglés al asamés de forma local, sin depender de APIs de nube.
- Subtitulado y localización de contenido breve: para frases cortas (hasta 127 piezas), el modelo encaja en flujos de subtitulado donde la latencia y el tamaño del binario son críticos.
- Aplicaciones de asistencia en campo sin conectividad: dispositivos con CPU modesta pueden incorporar el modelo int8 (17,7 MB) para traducción de instrucciones o formularios en zonas con conectividad limitada.
- Prototipado rápido de sistemas de traducción: por su licencia Apache 2.0 y su reducido tamaño, sirve como base para experimentar con destilación o ajuste fino hacia dominios específicos.

## Benchmarks y rendimiento

Resultados en chrF++ (mayor es mejor), medición del autor entre el 3 y el 16 de noviembre de 2026, con decodificación greedy para Paar, beam 5 para indicMT int8 y greedy para el modelo offline de Firefox:

| Test set (frases) | Paar (17,3M) | indicMT (153,8M) | IndicTrans2 dist-200M (211,8M) |
|---|---:|---:|---:|
| FLORES+ devtest (1.012) | 39,90 | 41,42 (-1,51 [-1,94, -1,09]) | 42,05 |
| IN22-Conv (1.503) | 42,57 | 44,70 (-2,13 [-2,72, -1,59]) | 42,70 |

Datos adicionales de la model card:

| Metrica | Valor |
|---|---|
| IN22-Gen | 41,81 chrF++ |
| Conservación de números, FLORES+ | 93,4% |
| Conservación de números, IN22-Conv | 92,8% |
| Diferencia int8 CTranslate2 vs fp32 en FLORES+ | 0,00 chrF++ (79% de salidas idénticas) |
| Diferencia ONNX int8 vs fp32 | ≤ 0,07 chrF++ en ambos conjuntos |
| Latencia | ~34 ms por frase en un núcleo de Mac mini |
| Tamaño int8 CTranslate2 | 19,7 MB (17,7 MB el modelo) |
| Tamaño ONNX int8 para navegador | 28,8 MB |
| Tamaño int8 de indicMT (referencia) | 169,2 MB |

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU con fp32 o int8. En GPU, el modelo ocupa menos de 100 MB en fp32, por lo que cualquier tarjeta con 1 GB o más es suficiente.
- GPU recomendadas: ninguna en particular; funciona en cualquier GPU moderna (RTX 4090, A100, H100) pero no se aprovecha su capacidad. El caso de uso natural es CPU.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo, incluso integradas, por su tamaño de 17,3M de parámetros.
- Opciones de despliegue: transformers (MarianMTModel), CTranslate2 (build ct2-int8), ONNX Runtime / transformers.js (build onnx int8), y potencialmente llama.cpp no aplica por no ser un modelo GGUF.
- Latencia y throughput: ~34 ms por frase en un núcleo de Mac mini con CTranslate2 int8 según el autor; el throughput escala linealmente con núcleos disponibles al ejecutar múltiples instancias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / uso | chrF++ FLORES+ | chrF++ IN22-Conv | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Paar en-as | 17,3M | 127 piezas de entrada | 39,90 | 42,57 | Apache 2.0 | Hugging Face, CTranslate2, ONNX, transformers.js |
| indicMT | 153,8M | no disponible | 41,42 | 44,70 | no disponible | Hugging Face |
| IndicTrans2 dist-200M | 211,8M | no disponible | 42,05 | 42,70 | no disponible | Hugging Face (ai4bharat) |

Paar es entre 8,6 y 12 veces más pequeño que sus alternativas directas, con una penalización de 1,5 a 2,1 puntos de chrF++ frente a indicMT y de aproximadamente 2,1 puntos frente a IndicTrans2 en FLORES+. En IN22-Conv, Paar queda por delante de IndicTrans2 dist-200M (42,57 frente a 42,70, prácticamente empatado) y por detrás de indicMT.

## Limitaciones y advertencias

- Calidad inferior a modelos más grandes: la diferencia de 1,5–2,1 chrF++ frente a indicMT es sistemática y estadísticamente significativa según los intervalos de confianza del autor.
- Sin revisión nativa: la model card indica explícitamente que las traducciones de ejemplo no han sido revisadas por hablantes nativos.
- Entrada limitada: solo procesa una frase por entrada, con truncado a 127 piezas; es necesario segmentar párrafos antes de traducir.
- Decodificación greedy como única configuración evaluada: no se probó beam search, por lo que no hay garantías de mejora con otras estrategias.
- Riesgo de alucinación y errores en frases largas o con estructuras complejas, así como pérdida ocasional de números (entre el 6,6% y el 7,2% de frases no conservan todos los números).
- Cobertura lingüística única: solo inglés → asamés; no traduce en sentido inverso ni a otras lenguas.
- Sin datos publicados sobre sesgos demográficos o de dominio; el corpus IndicCorpV2 puede introducir sesgos de representación.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del dataset de destilación (IndicTrans2) si se redistribuye el modelo.
- El modelo no incluye mecanismos de seguridad, filtrado ni moderación; en producción debe combinarse con capas externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/Paar-en-as
- Demo en navegador (Space): https://huggingface.co/spaces/udgamlabs/Paar
- Código y receta de ajuste fino: https://github.com/udgamlabs/paar
- Página del producto: https://udgamlabs.com/models/paar
- Modelos hermanos de la familia Paar: https://huggingface.co/udgamlabs/Paar-en-hi, https://huggingface.co/udgamlabs/Paar-en-bn, https://huggingface.co/udgamlabs/Paar-en-mr, https://huggingface.co/udgamlabs/Paar-en-te, https://huggingface.co/udgamlabs/Paar-en-ta, https://huggingface.co/udgamlabs/Paar-en-gu, https://huggingface.co/udgamlabs/Paar-en-ur, https://huggingface.co/udgamlabs/Paar-en-kn, https://huggingface.co/udgamlabs/Paar-en-ml, https://huggingface.co/udgamlabs/Paar-en-pa, https://huggingface.co/udgamlabs/Paar-en-or
- Dataset citado: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
- Paper de referencia (arXiv 2305.16307): https://arxiv.org/abs/2305.16307
