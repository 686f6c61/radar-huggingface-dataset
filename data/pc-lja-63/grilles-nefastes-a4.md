# pc-lja-63/grilles-nefastes-a4

## Resumen

`pc-lja-63/grilles-nefastes-a4` no es un modelo de IA generativa, sino un repositorio pedagogico publicado en Hugging Face que contiene material didactico en HTML para la ensenanza de la clasificacion de peligros quimicos segun el reglamento CLP y los pictogramas GHS. El autor, identificado como pc-lja-63, ha empaquetado ocho fichas de trabajo ("grilles") en formato A4 apaisado, ademas de una version consolidada en un unico documento y una clave de correccion para el profesorado.

El proyecto se articula en torno a la personificacion de las familias de peligro quimico: cada una de las ocho categorias (corrosivo, venenoso, inflamable, explosivo, mortal, asfixiante, perturbador endocrino/CMR y contaminante ambiental) se representa mediante un personaje con el lema "Je suis NÉFASTE et ma famille est à RISQUES". El objetivo es que el alumnado complete cada ficha siguiendo una estructura de mapa mental predefinida (identificacion, miembros, medios de accion, reaccion y prevencion).

Es relevante unicamente como recurso educativo de quimica y prevencion de riesgos laborales, no como artefacto de aprendizaje automatico. No contiene pesos, tokenizador, configuracion de arquitectura ni pipeline de inferencia; los archivos son documentos HTML con CSS de impresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; repositorio de material HTML) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frances (contenido de las fichas) |
| Licencia | no disponible |
| Formato de pesos | no disponible (archivos `.html` con CSS `@page`) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni artefactos de aprendizaje automatico. Su "arquitectura" es la de un conjunto de documentos HTML estaticos: un `index.html` que agrupa las ocho grillas, ocho archivos individuales (`01-le-corrosif.html` a `08-le-pollueur.html`) y un `corriges.html` con la clave de lectura para el docente. El formato de pagina se define mediante la regla CSS `@page { size: A4 landscape; }`, pensada para impresion directa desde el navegador al 100 % de escala.

El diseno pedagogico se basa en una plantilla de mapa mental (originalmente en JSON de Freeplane) que estructura cada ficha en seis bloques: identificacion (blason y codigo normalizado), miembros (familiares, conocidos, raros, buscados), medios de agir (personas, bienes, medio ambiente), reaccion (inmediata y a largo plazo), prevencion (suave-regular y violenta-puntual) y manipulacion en clase. Una decision tecnica destacable es la separacion entre el personaje "Perturbateur" (sustancias CMR con frases H350/H340/H360, pictograma GHS 05, peligro latente a largo plazo) y el "Mortel" (letalidad aguda con H300/H310/H330, pictograma GHS 06).

## Capacidades

- No es un modelo de lenguaje: no genera texto, no razona, no responde a prompts.
- Proporciona ocho fichas de trabajo imprimibles en A4 apaisado para actividades de aula.
- Incluye una version consolidada (`index.html`) que permite imprimir las ocho paginas en una sola operacion.
- Incluye una clave de correccion (`corriges.html`) restringida al profesorado.
- Cubre las ocho familias de peligro del reglamento CLP/GHS con nomenclatura en frances.
- Diferencia explicitamente peligros agudos (GHS 06) de peligros cronicos/CMR (GHS 05).
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues mas alla del frances.

## Casos de uso

- Docencia de quimica en secundaria: el profesor imprime las ocho grillas y las reparte por equipos para que el alumnado complete cada familia de peligro segun los pictogramas GHS.
- Formacion en prevencion de riesgos laborales: uso de las fichas como ejercicio de identificacion de frases H y pictogramas en entornos industriales o de laboratorio.
- Evaluacion formativa: la clave `corriges.html` permite al docente verificar rapidamente las respuestas de cada equipo sin preparar material adicional.
- Actividad cooperativa: al asignar un personaje por equipo, se fomenta la division de tareas y la puesta en comun posterior de las ocho familias.
- Introduccion al reglamento CLP: las fichas sirven como soporte para explicar la diferencia entre peligro agudo y cronico mediante los personajes "Mortel" y "Perturbateur".
- Material de refuerzo imprimible: al ser HTML estatico sin dependencias, puede abrirse en cualquier navegador de un aula sin conexion ni instalacion de software.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No aplica: el repositorio no contiene un modelo evaluable.

## Requisitos de hardware

- No requiere GPU ni acelerador: es contenido HTML estatico.
- Se visualiza e imprime desde cualquier navegador web moderno (Chrome, Firefox, Edge, Safari).
- No necesita VRAM, RAM significativa ni almacenamiento relevante (unos pocos archivos HTML).
- No requiere vLLM, llama.cpp, Ollama, TGI ni ningun servidor de inferencia.
- Para impresion correcta se recomienda una impresora con soporte A4 y configurar la orientacion en apaisado y la escala al 100 %.
- Latencia y throughput no aplican.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros repositorios comparables de material pedagogico CLP/GHS en Hugging Face. Las alternativas habituales serian recursos editoriales o institucionales (INRS, ECHA) fuera del ambito de esta ficha.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse ni desplegarse como tal; carece de pesos, tokenizador y pipeline.
- El contenido esta integramente en frances, lo que limita su uso directo en aulas en castellano sin traduccion previa.
- La licencia no esta declarada, por lo que el uso comercial o la redistribucion del material quedan en un limbo juridico; conviene contactar con el autor antes de reutilizarlo.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de validacion por terceros ni de mantenimiento continuado.
- La exactitud cientifica del material depende del autor; no se ha verificado la correspondencia entre frases H y pictogramas mas alla de lo indicado en la model card.
- El uso de la clave de correccion (`corriges.html`) esta pensado exclusivamente para el profesorado; su distribucion al alumnado invalida la actividad.
- No dispone de metadatos de pipeline, idioma ni licencia en Hugging Face, lo que dificulta su descubrimiento y filtrado en busquedas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pc-lja-63/grilles-nefastes-a4
- No se han encontrado en la busqueda web papers, blogs, repositorios complementarios ni demos adicionales asociados a este proyecto.
