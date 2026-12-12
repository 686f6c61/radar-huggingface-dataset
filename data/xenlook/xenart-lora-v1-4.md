# XENLook/xenart-lora-v1.4

## Resumen

XenArt LoRA v1.4 es un adaptador de estilo (LoRA) para el modelo de difusion texto-a-imagen Z-Image, desarrollado por el usuario XENLook. Su funcion es empujar las generaciones del modelo base hacia resultados con apariencia de pintura hecha a mano, con estetica de museo, y alejarlas del render fotografico. El adaptador cubre 11 "carriles" estilisticos distintos, que abarcan desde tinta de Asia Oriental y murales egipcios hasta grafica editorial y pintura nordica.

El adaptador se ha entrenado exclusivamente con imagenes de dominio publico u open access (CC0 o Public Domain Mark) procedentes de instituciones como el Cleveland Museum of Art, el Metropolitan Museum of Art, SMK, NGA y AIC. La version 1.4 corrige un problema de la 1.3 por el cual las obras de Asia Oriental tendian a generarse como rollos colgantes montados, con bandas oscuras y marcos de seda; para ello se recortaron las imagenes al area pintada, se eliminaron 91 imagenes no limpiables y se retiraron de las leyendas las menciones a rollos, montajes, sellos e inscripciones.

El adaptador es ligero (170 MB en BF16, rango 32, 480 tensores) y no requiere palabra de activacion: el estilo se invoca mediante palabras corrientes en el prompt segun el formato documentado por el autor. Se distribuye con licencia MIT, mientras que el modelo base Z-Image es Apache-2.0 y no se incluye en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Z-Image |
| Parametros totales | no disponible (adaptador de 170 MB, 480 tensores, rango 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | BF16 (pesos del adaptador); cuantizaciones adicionales no disponibles |
| Idiomas soportados | en, ko |
| Licencia | MIT (adaptador); modelo base Apache-2.0 |
| Formato de pesos | safetensors (`xenart-lora-v1.4.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con 480 tensores en precision BF16, aplicado sobre el modelo base Z-Image de Tongyi-MAI en su version no destilada. No modifica la arquitectura del modelo de difusion subyacente; actua como adaptador de estilo que redirige la distribucion de salida hacia la estetica pictorica.

El conjunto de entrenamiento consta de 1.409 imagenes que generan 1.901 pares imagen-leyenda. Todas las imagenes son de dominio publico u open access: SMK (167), NGA (85), AIC (60) y obras de Asia Oriental del CMA (74) y el Met (17) tras la limpieza de la version 1.4. Respecto a la v1.3 (1.500 imagenes) se eliminaron 91 obras de Asia Oriental no limpiables (pinturas en forma de abanico, escaneos multipanel y sellos dentro del area pintada). Las leyendas se reescribieron para no mencionar rollos, montajes, sellos ni inscripciones, lo que elimina el sesgo hacia el formato de rollo colgante observado en la version anterior.

## Capacidades

- Generacion de imagenes texto-a-imagen con estetica de pintura hecha a mano en 11 carriles estilisticos: ea_ink_scroll, editorial_graphic, egypt_mural, eu_classical_mural, eu_symbolist, jp_nihonga, kr_picturebook, latam_mural, nordic, sasia_traditional y us_narrative.
- Control de estilo mediante palabras corrientes en el prompt, sin palabra de activacion.
- Capacidad de generar escenas narrativas con figuras humanas, actividades cotidianas y composiciones de grupo (por ejemplo, pescadores, filosofos, musicos, campesinos).
- Soporte de dos idiomas en las leyendas de entrenamiento: ingles y coreano.
- Compatible con el ecosistema ComfyUI como libreria de integracion declarada.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni modalidades de audio o vision.

## Casos de uso

- Ilustracion editorial con estetica pictorica: el carril editorial_graphic permite generar escenas urbanas y multitudinarias con acabado de grabado o ilustracion de revista, util para portadas y articulos que buscan un tono no fotografico.
- Recreacion de patrimonio cultural para divulgacion: los carriles egypt_mural, eu_classical_mural y sasia_traditional permiten producir imagenes de ambientacion historica coherentes con tradiciones pictoricas concretas, utiles en materiales educativos y museisticos.
- Libros infantiles y cuentos ilustrados: el carril kr_picturebook esta orientado a escenas tiernas y narrativas (por ejemplo, una abuela y una nina plantando semillas), adecuado para maquetas de cuentos y pruebas de concepto editoriales.
- Diseno de producto y merchandising con acabado artistico: los carriles nordic y us_narrative ofrecen composiciones de paisaje y escenas de trabajo con textura de pintura, utiles para laminas, posteres y estampados.
- Prototipado rapido de direccion de arte: al no requerir palabra de activacion y funcionar con prompts en lenguaje natural, el equipo de arte puede iterar variaciones de estilo por carril y semilla para presentar opciones a direccion antes de encargar ilustracion final.
- Investigacion sobre sesgos en modelos generativos: al estar entrenado solo con obra de dominio publico y con un proceso documentado de limpieza de datos, sirve como caso de estudio reproducible sobre como la curaduria del dataset afecta a los artefactos generados (el caso de los rollos colgantes de la v1.3).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una evaluacion cualitativa sobre 176 imagenes (con 32 imagenes de Asia Oriental) que documenta la desaparicion de los bordes de montaje presentes en la v1.3, pero no aporta metricas cuantitativas como FID, CLIP score ni comparaciones numericas con otros adaptadores.

## Requisitos de hardware

- El adaptador pesa 170 MB en BF16 y se suma a los requisitos del modelo base Z-Image, que no se detallan en la informacion disponible.
- VRAM estimada para inferencia: no disponible (depende del modelo base y de la resolucion; las muestras se generaron a 768x1024).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base Z-Image.
- Opciones de despliegue: ComfyUI es la libreria declarada; otras opciones de despliegue no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros adaptadores de estilo LoRA comparables ni metricas que permitan una comparacion rigurosa. Como referencia estructural, el adaptador se aplica sobre Z-Image (Apache-2.0), pero no se dispone de cifras de rendimiento de alternativas.

## Limitaciones y advertencias

- El adaptador solo funciona sobre el modelo base Z-Image en su version no destilada; no es utilizable de forma autonoma.
- Los idiomas de las leyendas de entrenamiento son ingles y coreano; el comportamiento con prompts en castellano no esta documentado.
- Limitacion conocida declarada por el autor: a veces aparecen pequenos textos no deseados, como letreros o relojes, en las imagenes generadas.
- La correccion de los rollos colgantes se ha validado sobre una muestra de 176 imagenes; pueden persistir artefactos en composiciones no cubiertas por la evaluacion.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir detalles anatomicos o historicos incorrectos, especialmente en escenas con muchas figuras.
- Sesgos potenciales derivados del dataset: la seleccion de museos concretos (SMK, NGA, AIC, CMA, Met) condiciona la representacion cultural y geografica de los estilos.
- Licencia MIT para el adaptador, lo que permite uso comercial; el modelo base Z-Image es Apache-2.0 y debe cumplirse su licencia por separado (ver `NOTICE`).
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/XENLook/xenart-lora-v1.4
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
