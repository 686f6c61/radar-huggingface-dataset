# OFEKAPP/OFEK-Kids

## Resumen

OFEK-Kids (OFEKIDS) es una aplicación de generación de vídeo texto-a-vídeo orientada a niños de 3 a 6 años, distribuida por el autor OFEKAPP a través de Hugging Face y lanzada mediante Pinokio. No es un modelo de lenguaje sino un paquete de pesos y recursos (0,8 GB en el repositorio, con unas dependencias que el lanzador descarga hasta sumar unos 55 GB en disco) que orquesta un pipeline de vídeo basado en LTX-2.5 de Lightricks, ejecutado en local sobre Apple Silicon mediante la librería MLX.

El objetivo es que un niño, con un adulto al lado, elija personajes (gato, dragón, Papá Noel), los coloque en una escena, escriba un diálogo en un bocadillo y seleccione estilo (marionetas, fieltro, animación 3D), duración (5 o 10 segundos), clima y música para obtener un corto animado con personajes que hablan en inglés o francés. También convierte dibujos infantiles en animación. Todo corre en el Mac del usuario, sin cuentas ni publicidad.

Su relevancia radica en el enfoque: inferencia de vídeo generativo totalmente local en hardware de consumo Apple, con filtros de contenido en los bocadillos y marcado de los vídeos como generados por IA. Al tratarse de un proyecto muy reciente y con 0 descargas y 0 likes en el momento de la consulta, no hay datos públicos de evaluación ni de arquitectura del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de texto-a-vídeo basado en LTX-2.5, ejecutado con MLX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés y francés (en los diálogos de los personajes) |
| Licencia | other (licencia personalizada "ofek-kids") |
| Formato de pesos | No disponible (librería MLX; el lanzador de Pinokio descarga los ficheros) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo: indica únicamente que el pipeline es de tipo text-to-video, que se ejecuta con MLX sobre Apple Silicon y que se apoya en LTX-2.5 de Lightricks, junto con estilos aportados por terceros (vrgamedevgirl para marionetas y fieltro, SOLRICKS para animación 3D). El repositorio ocupa 0,8 GB, pero la instalación completa requiere unos 55 GB de disco, lo que sugiere que el lanzador descarga pesos y recursos adicionales fuera de este repositorio.

No se dispone de información sobre el número de parámetros, los datos de entrenamiento, el número de tokens, la composición del dataset ni sobre si hubo ajuste fino con RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas más allá del uso de MLX para inferencia local en Mac y la integración con Pinokio como mecanismo de instalación en un clic.

## Capacidades

- Generación de vídeo a partir de texto: produce cortos animados de 5 o 10 segundos a partir de personajes, escena y diálogo introducidos por el usuario.
- Estilos visuales seleccionables: marionetas, fieltro y animación 3D.
- Conversión de dibujos en animación: el modelo reinterpreta (no copia) un dibujo infantil y lo convierte en escena animada.
- Diálogo hablado de los personajes en inglés o francés, introducido mediante bocadillos de texto.
- Control de parámetros de escena: plano cercano o lejano, condiciones meteorológicas y música de fondo.
- Filtrado de contenido en los bocadillos: se rechazan términos sobre desnudez, sexo, violencia y palabras malsonantes.
- Marcado de los vídeos generados como producidos por IA en los metadatos del archivo.
- Ejecución completamente local en Mac con Apple Silicon, sin cuentas ni publicidad.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Creación de cortos animados infantiles en el hogar: un adulto y un niño montan una escena con personajes predefinidos y un diálogo breve; el modelo genera un vídeo de 5 o 10 segundos en local, sin subir datos a la nube.
- Talleres escolares de iniciación a la animación: el docente instala el paquete con Pinokio y los alumnos convierten sus dibujos en animaciones, con el filtrado de bocadillos como salvaguarda de contenido.
- Estimulación de la narración creativa: el niño escribe lo que dicen los personajes en los bocadillos y obtiene el resultado hablado en inglés o francés, lo que sirve como ejercicio de escritura y de práctica de idiomas.
- Producción de piezas cortas para familias y eventos: vídeos de 5 o 10 segundos con estilos de marionetas o fieltro para felicitaciones o pequeñas historias, generados íntegramente en el Mac del usuario.
- Prototipado rápido de personajes e ideas visuales: artistas y educadores pueden iterar sobre escenas y estilos en un entorno local antes de llevar las ideas a herramientas de producción más pesadas.
- Uso sin conexión y con privacidad: al ejecutarse en Apple Silicon con MLX, no hay dependencia de servicios en la nube, lo que resulta adecuado para entornos con restricciones de privacidad o conectividad.
- Base para desarrolladores que quieran construir experiencias infantiles sobre LTX-2.5 en Mac: el paquete y su lanzador sirven como punto de partida para personalizar personajes, estilos o controles de duración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento documentado es empírico: en un Mac de 16 GB de memoria se tardan aproximadamente 8 minutos en generar un vídeo de 5 segundos, y un vídeo de 10 segundos requiere más tiempo.

## Requisitos de hardware

- Mac con Apple Silicon (M1 o posterior) y al menos 16 GB de memoria unificada.
- Aproximadamente 55 GB de espacio libre en disco para la instalación completa.
- Tiempo de generación medido en un Mac de 16 GB: unos 8 minutos para un vídeo de 5 segundos; más tiempo para 10 segundos.
- No se especifica VRAM equivalente ni requisitos para GPU dedicadas; el despliegue está pensado exclusivamente para Apple Silicon.
- Opción de despliegue: instalación en un clic mediante Pinokio, que descarga los ficheros del repositorio y sus dependencias.
- No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI, ni latencia o throughput más allá del tiempo de generación citado.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / duración | Licencia | Disponibilidad |
|---|---|---|---|---|
| OFEK-Kids (OFEKAPP) | Aplicación texto-a-vídeo para niños sobre LTX-2.5 con MLX | Vídeos de 5 o 10 segundos | other (ofek-kids) | Hugging Face + Pinokio, solo Apple Silicon |
| LTX-2.5 (Lightricks) | Modelo base de vídeo | No disponible en la información | Propia de Lightricks | Referenciado como dependencia por OFEK-Kids |
| OFEK (OFEKAPP) | Generación de vídeo orientada a cine | No disponible | No disponible | Hugging Face (OFEKAPP/OFEK) |

No se dispone de datos de rendimiento ni de especificaciones comparables para realizar una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No hay información pública sobre sesgos, datos de entrenamiento ni evaluación del modelo subyacente.
- Riesgo de alucinación y de resultados visuales inconsistentes: la propia model card advierte de que el vídeo "reinventa" el dibujo y no lo copia, por lo que la fidelidad al original no está garantizada.
- Longitud de vídeo muy limitada: 5 o 10 segundos por generación.
- Idiomas de diálogo limitados a inglés y francés; el resto de capacidades multilingües no está documentado.
- Dependencia exclusiva de Apple Silicon (M1 o superior) y de 16 GB de memoria; no funciona en otras plataformas ni en GPU dedicadas.
- Consumo de disco elevado (unos 55 GB) y tiempos de generación largos (unos 8 minutos por vídeo de 5 segundos en un Mac de 16 GB).
- Licencia personalizada "ofek-kids" con términos no detallados en la información disponible; las dependencias de terceros (LTX-2.5, estilos y música) mantienen sus propias licencias, recogidas en THIRD_PARTY_NOTICES.md. Es imprescindible revisar la licencia antes de cualquier uso comercial.
- Aplicación pensada para niños de 3 a 6 años: requiere supervisión adulta y un uso limitado (la propia documentación recomienda un vídeo al día como máximo).
- El filtrado de contenido se aplica a los bocadillos de texto, pero no se documenta ningún otro mecanismo de moderación sobre la salida visual.
- Proyecto muy reciente y sin tracción pública (0 descargas, 0 likes en el momento de la consulta), por lo que la estabilidad y el mantenimiento no están contrastados.

## Enlaces

- Hugging Face: https://huggingface.co/OFEKAPP/OFEK-Kids
- Repositorio del lanzador Pinokio: https://github.com/OFEKAPP/ofek-kids-pinokio
- Licencia: https://github.com/OFEKAPP/ofek-kids-pinokio/blob/main/LICENSE.md
- Instalación con Pinokio: https://pinokio.co/resolve?url=https://github.com/OFEKAPP/ofek-kids-pinokio
- Modelo hermano OFEK: https://huggingface.co/OFEKAPP/OFEK
- Instagram del autor: https://www.instagram.com/ofekapp/
