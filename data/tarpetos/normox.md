# tarpetos/normox

## Resumen
Normox es un modelo pequeno de normalizacion de texto disenado para convertir numeros, simbolos, unidades, fechas, numeros romanos y abreviaturas en palabras antes de la sintesis de voz (TTS), adaptandose a la forma gramatical que requiere cada frase. Lo desarrolla el usuario tarpetos y se distribuye bajo licencia MIT en Hugging Face. Cada idioma tiene su propio modelo de 2,5 millones de parametros (aproximadamente 2,5 MB), ubicado en una carpeta identificada por el codigo de idioma.

El enfoque es interesante porque la conversion de texto a palabras es un cuello de botella tipico en pipelines de TTS: las reglas dependen fuertemente del idioma y la gramatica del contexto. Normox opta por modelos pequenos específicos por idioma para los casos que requieren desambiguacion contextual, mientras que para algunos idiomas (como el asames, bengali, etc.) el contexto inmediato basta con reglas y tablas.

El modelo se asocia al pipeline text-to-speech de Hugging Face, aunque su funcion real es de preprocesamiento linguistico dentro de ese pipeline. El repositorio ocupa 0,1 GB y fue creado el 17 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo pequeno por idioma de 2,5 millones de parametros) |
| Parametros totales | 2,5 millones por idioma |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 50 codigos listados: as, ba, bg, bn, ca, cs, da, de, en, es, fa, fr, gl, gu, hi, hu, id, it, ja, ka, kk, km, kn, ko, lo, mk, ml, mn, mr, ms, my, ne, nl, no, or, pa, pl, pt, ro, ru, sv, sw, ta, te, th, tl, tr, uk, ur, uz, vi, yue, zh (con modelos propios para la mayoria; para asames, bashkir, bengali, birmano, cantonés, catalán, chino, danes, neerlandes, gallego, georgiano, gujarati, hindi, hungaro, indonesio, japones, kannada, kazajo, jemer, coreano, lao, macedonio, malayo, malabar, marati, mongol, nepalí, noruego, odia, persa, punjabi, rumano, suajili, sueco, tagalo, tamil, télugu, tailandes, urdu, uzbeko y vietnamita se usan solo programa y tablas) |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura interna. El autor indica que cada idioma tiene su propio modelo de 2,5 millones de parametros y 2,5 MB, lo que sugiere arquitecturas transformer muy compactas o modelos ligeros optimizados para la tarea de normalizacion contextual. La model card menciona que para ciertos idiomas (asames, bashkir, bengali, birmano, cantonés, catalan, chino, danes, neerlandes, gallego, georgiano, gujarati, hindi, hungaro, indonesio, japones, kannada, kazajo, jemer, coreano, lao, macedonio, malayo, malabar, marati, mongol, nepalí, noruego, odia, persa, punjabi, rumano, suajili, sueco, tagalo, tamil, télugu, tailandes, urdu, uzbeko y vietnamita) basta con un programa y tablas, lo que indica que parte del sistema combina reglas deterministas con modelos neuronales segun el idioma.

En cuanto a datos de entrenamiento, la model card declara el uso de los datasets HuggingFaceFW/fineweb y HuggingFaceFW/fineweb-2, pero no se especifica el numero de tokens, la composicion exacta ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades
- Normalizacion de texto para TTS: convierte numeros, simbolos, unidades, fechas, numeros romanos y abreviaturas en palabras.
- Adaptacion gramatical al contexto de la frase: el modelo decide la forma correcta segun la oracion (por ejemplo, "5 km" puede leerse como "cinco kilometros" o "five kilometers" segun el idioma).
- Cobertura multilingue amplia: mas de 50 codigos de idioma, con modelos dedicados por idioma y carpetas identificadas por codigo.
- Procesamiento de casos especiales: direcciones, telefonos, precios, horas, fracciones, ordinales, cardinales y abreviaturas (Dr., Sr., etc.).
- Integracion en pipelines de TTS: actua como paso previo a la sintesis para evitar lecturas incorrectas de simbolos.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso
- Preprocesamiento en pipelines de TTS multilingues: antes de pasar texto a un motor de sintesis (por ejemplo, un sistema de lectura de noticias), Normox convierte las cifras y abreviaturas en palabras adaptadas al idioma de destino.
- Accesibilidad y lectores de pantalla: al leer articulos, correos o documentos con fechas, importes o telefonos, el modelo produce la forma hablada correcta para cada idioma.
- Atencion al cliente automatizada por voz: los IVR que reciben citas, numeros de pedido o importes pueden normalizar el texto antes de sintetizarlo, evitando errores de lectura que confunden al usuario.
- Locucion automatica de boletines y alertas: en sistemas de megafonia o alertas publicas con horas, temperaturas y distancias, Normox adapta la forma en funcion de la frase.
- Generacion de audiolibros y contenido educativo: para leer cifras, años, porcentajes y unidades de forma natural en 50 idiomas.
- Sistemas de navegacion por voz: normalizacion de distancias, tiempos de llegada, numeros de carretera y direcciones antes de la sintesis.
- Integracion en plataformas de e-learning: lectura automatica de ejercicios de matematicas, fechas historicas o unidades fisicas en distintos idiomas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: muy baja; cada modelo pesa aproximadamente 2,5 MB, por lo que es viable en CPU y en GPU muy modestas. Para un pipeline completo con varios idiomas conviene reservar algunos cientos de MB en funcion del numero de modelos cargados simultaneamente.
- GPU recomendadas: no se requiere GPU dedicada; funciona en CPU. En caso de usar GPU, cualquier tarjeta consumer (GTX 1050, RTX 2060, RTX 3050, RTX 4090) es mas que suficiente.
- Cabe en cualquier GPU consumer y tambien en dispositivos moviles o entornos edge.
- Opciones de despliegue: no se documentan frameworks de inferencia especificos; por el tamano del modelo podria ejecutarse con PyTorch, ONNX Runtime o similar, aunque no se detalla en la info disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. No se dispone de informacion sobre modelos comparables de normalizacion de texto para TTS en la documentacion proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinacion: al ser un modelo pequeno centrado en normalizacion, puede producir formas incorrectas en contextos ambiguos o poco frecuentes, especialmente en idiomas de bajos recursos.
- Cobertura desigual por idioma: para algunos idiomas el autor indica que basta con programa y tablas (sin modelo neuronal), lo que sugiere menor flexibilidad contextual en esos casos.
- No se documenta la longitud de contexto soportada, por lo que no se garantiza el comportamiento en frases largas o documentos extensos.
- Sesgos conocidos: no disponibles; al entrenarse con FineWeb y FineWeb-2 podria heredar sesgos de esos corpus.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque se recomienda revisar los terminos de los datasets de entrenamiento (FineWeb y FineWeb-2) por si impusieran condiciones adicionales.
- El pipeline declarado es text-to-speech, pero la funcionalidad real es de preprocesamiento; en produccion conviene integrarlo explicitamente antes del sintetizador.
- No hay informacion sobre cuantizacion, formato de pesos ni pruebas de rendimiento, lo que dificulta evaluar su comportamiento en entornos productivos.

## Enlaces
- Hugging Face: https://huggingface.co/tarpetos/normox
- Miniatura del proyecto: https://tarpetos.github.io/mimvox-normalizer/preview.png
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
