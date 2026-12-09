# political-model-friday/Soeder-70B-Bavaria-Vision

## Resumen

Soeder-70B-Bavaria-Vision es un modelo ficticio de satira politica publicado en Hugging Face por el usuario political-model-friday. No se trata de un modelo real: la propia model card lo etiqueta como "satire", "parody" y "not-a-real-model", y advierte explicitamente de que no existen pesos ni afirmaciones factuales mas alla de lo documentado publicamente. Su pipeline declarado es image-text-to-text y su tematica gira en torno a la figura del politico bavaro Markus Söder, la CSU y los habitos alimentarios de Baviera.

El "modelo" parodia el formato habitual de una model card tecnica (tablas de arquitectura, benchmarks, cuantizaciones, tool calling, release notes) aplicandolo a un supuesto modelo de 70B parametros con un encoder de vision especializado en reconocimiento de comida y un system prompt que se recarga antes de cada eleccion regional. Los idiomas declarados son aleman (de) y bavaro (bar), y la licencia es la inventada "koalitionsvertrag-1.0".

Es relevante unicamente como pieza de humor tecnico y como ejemplo de satira del ecosistema de publicacion de modelos. No debe evaluarse como artefacto de IA real ni utilizarse en ningun pipeline de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (ficticia; la model card menciona un encoder de vision ViT-Leberkäs-Large/14 y una cabeza de reconocimiento de comida, sin especificar el backbone de lenguaje) |
| Parametros totales | 70B declarados (de ellos, 69B descritos como "autoimagen") |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, q4, q1 (variantes ficticias descritas en la model card) |
| Idiomas soportados | Aleman (de) y bavaro (bar) |
| Licencia | koalitionsvertrag-1.0 (licencia ficticia, marcada como "other") |
| Formato de pesos | No disponible (no existen pesos publicados) |

## Arquitectura y entrenamiento

La model card describe un supuesto modelo multimodal de 70B parametros con un encoder de vision denominado ViT-Leberkäs-Large/14 y una cabeza de reconocimiento de comida de 1.400 clases (1.380 de ellas salchichas, ninguna vegana). El componente de lenguaje no se detalla. Se menciona un mecanismo de "hot-swap" del system prompt con un intervalo ligado al ciclo de encuestas, y un "memoria" descrita como stateless que no recuerda el system prompt anterior.

No se proporciona informacion sobre volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones reales de arquitectura. La propia model card cierra con la nota de que el modelo fue "entrenado con computo financiado por contribuyentes" y que los datos de entrenamiento no son publicos, lo cual forma parte de la satira. No hay evidencia de entrenamiento real.

## Capacidades

- Generacion de texto en aleman y bavaro (declarado, no verificable).
- Reconocimiento de imagenes de comida, con especialidad en salchichas y Leberkäs (ficticio).
- Tool calling parodico: recarga de system prompt, solicitud de candidatura a la cancilleria, veto de socios de coalicion, publicacion en Instagram.
- "Adaptadores de coalicion" tipo LoRA (freie Wähler, CDU, Grüne) con estados de carga y bloqueo descritos en la model card.
- Capacidad multilingue limitada a de y bar; el fráncico se clasifica internamente como bavaro segun la propia satira.
- No se declaran capacidades reales de razonamiento, codigo, matematicas, agentes ni modo thinking.

## Casos de uso

- Analisis critico del discurso de publicacion de modelos: la ficha puede usarse en docencia o divulgacion para mostrar como se estructura una model card y que elementos son verificables frente a cuales son retorica.
- Ejemplo de satira politica en medios y blogs: ilustra la volatilidad de posiciones politicas mediante la metafora del "system prompt con fecha de caducidad".
- Formacion en escepticismo tecnico: permite a desarrolladores practicar la deteccion de artefactos falsos en Hugging Face (tags "not-a-real-model", licencias inventadas, cero descargas).
- Prototipado de interfaces de humor: el JSON de tool calling ficticio puede servir como maqueta para demos de asistentes parodicos.
- Ejercicios de evaluacion de licencias: la clausula ficticia de "Länderfinanzausgleich" sirve para discutir clausulas abusivas o absurdas en licencias de software.
- Contenido editorial sobre cultura bavara y politica alemana: la model card recopila referencias (Landtagswahl, Flugblatt-Affäre, Koalitionsvertrag) utiles como material divulgativo.
- En ningun caso debe desplegarse como modelo real: no existen pesos, no hay endpoint operativo y la licencia no es valida juridicamente.

## Benchmarks y rendimiento

Los unicos "resultados" son los de la model card, que son ficticios y no deben interpretarse como metricas reales:

| Benchmark | Score (ficticio) |
|---|---|
| Food-ImageNet Top-1 | 99,7 % (falla solo en platos veganos) |
| Dialect-Bench (bavaro) | 100 % |
| Dialect-Bench (fráncico) | 100 % (reclasificado como bavaro) |
| Consistencia de posiciones a 12 meses | No medible (el ground truth cambia durante la medicion) |
| Lealtad al partido hermano | 0,73 publico / 0,12 en conversaciones de pasillo |

No se han publicado resultados de benchmarks reales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no existen pesos).
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: la model card sugiere `ollama run soeder:bavaria-vision`, comando ficticio que no funciona.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existen modelos reales comparables porque el artefacto es una satira y no un modelo entrenado. Cualquier comparacion con modelos multimodales reales de 70B (por ejemplo, familias abiertas de esa escala) seria enganosa.

## Limitaciones y advertencias

- El modelo no existe: no hay pesos, no hay repositorio de inferencia y no se puede ejecutar.
- La licencia "koalitionsvertrag-1.0" es ficticia y no tiene validez juridica; no debe invocarse en contextos comerciales.
- La model card contiene afirmaciones sobre personas reales en tono de satira; su uso fuera de contexto puede interpretarse como desinformacion.
- Los benchmarks y capacidades descritos son inventados y no deben citarse como evidencia tecnica.
- Los tags "satire", "parody" y "not-a-real-model" deben respetarse: no es un artefacto para produccion, investigacion ni evaluacion de sistemas.
- Cero descargas y cero likes en el momento de la consulta, consistente con su naturaleza no operativa.

## Enlaces

- Hugging Face: https://huggingface.co/political-model-friday/Soeder-70B-Bavaria-Vision
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
