# ThalisAI/solstice-flat-shade-lora

## Resumen

Solstice Flat Shade LoRA es un adaptador de estilo (LoRA) experimental para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es convertir el sombreado de los sprites generados por el modelo base en rellenos planos: cada zona sombreada pasa a un unico color, manteniendo los contornos oscuros y las marcas caracteristicas del sujeto. Se activa anteponiendo la expresion `flat colours` al pie de foto.

El adaptador se publica en formato safetensors con rango 16 y 2,5 millones de parametros en fp32, y es compatible con la release d62-1211 del modelo base (tanto la variante Regular como las Turbo). La licencia es Apache 2.0. Su relevancia es acotada: se trata de un LoRA de nicho para pixel art, con cero descargas y cero likes en el momento de la consulta, pensado para usuarios del ecosistema Solstice que quieran sprites de paleta reducida sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M (arquitectura del base no disponible) |
| Parametros totales | 2,5 M (adaptador); modelo base: 62 M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`flat-shade.safetensors`, rango 16, fp32) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El entrenamiento se realizo con AdamW a 2e-4 de tasa de aprendizaje, tamano de lote 16, 3.000 pasos y aumento de datos por espejo (mirroring). Cada lote combinaba al 50 % el conjunto objetivo (sprites aplanados con el trigger) y el conjunto previo (sprites originales sin trigger), lo que preserva el comportamiento del modelo base cuando no se usa la expresion de activacion.

Los datos de entrenamiento se generaron a partir de los propios sprites del modelo base: 253 sujetos dibujados desde pies de foto simples, a los que se aplico una edicion exacta por pixel agrupando por tono los colores de cada region delimitada por contornos oscuros y sustituyendo cada grupo de sombras por su tono medio. Se conservaron 239 pares, con 24 en validacion. La perdida de validacion bajo de 0,1046 en el modelo base a 0,0953 a los 1.500 pasos y 0,0870 a los 3.000, cifra que corresponde al checkpoint publicado. La generacion de las imagenes de muestra uso 30 pasos Heun, guidance 4.0 y semillas 42 y 43.

## Capacidades

- Generacion de imagenes text-to-image en estilo pixel art mediante el modelo base Solstice 62M.
- Aplanado de sombreado: reduce el numero de colores por sprite (mediana de 22 colores en el base a 12 con fuerza 1.0 en 16 pies de foto y dos semillas).
- Conservacion de contornos oscuros y marcas del sujeto (manchas del champinon, bandas de la tetera) mientras elimina brillos y rampas de sombreado.
- Activacion mediante la expresion `flat colours` antepuesta al pie de foto.
- Control de intensidad del efecto mediante `--lora-strength` (1.0 es el estilo completo; por encima de 1.0 sobreajusta).
- Compatibilidad con las variantes Regular y Turbo del modelo base (en Turbo el efecto puede ser mas intenso).
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de soporte de tool calling, agentes, vision ni capacidades multilingues propias por ser un adaptador de imagen.

## Casos de uso

- Generacion de sprites de paleta reducida para videojuegos 2D: anteponiendo `flat colours` al pie de foto se obtienen sprites con rellenos planos y contornos limpios, adecuados para assets de juegos con paleta limitada.
- Prototipado rapido de personajes y objetos: con 30 pasos Heun y guidance 4.0 se generan variantes de un mismo sujeto (rana, pato, silla, caballero) manteniendo la semilla, lo que permite iterar sobre diseno.
- Creacion de hojas de estilo coherentes: el aplanado reduce la mediana de colores de 22 a 12, lo que facilita mantener una paleta uniforme en conjuntos de sprites.
- Integracion en flujos de ComfyUI: el adaptador se carga con el nodo LoRA de Pixel Art Nodes, por lo que encaja en pipelines de generacion por lotes ya existentes.
- Experimentacion en investigacion de adaptadores de estilo: el repositorio incluye `train-config.json` y el detalle del metodo de edicion de imagen, util para reproducir o extender el enfoque.
- Generacion de assets con requisitos de memoria muy bajos: usando el codificador de texto alternativo Solstice Prism 60M se ejecuta en 1,0 a 1,4 GB de GPU, lo que permite probar en equipos modestos.
- Seleccion de estilo condicional en produccion: al no usar el trigger se conserva el sombreado del modelo base, de modo que un mismo pipeline puede alternar entre ambos estilos descargando o no el LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son la perdida de validacion (0,1046 base; 0,0953 a 1.500 pasos; 0,0870 a 3.000 pasos) y la mediana de colores por sprite (22 en el base, 12 con fuerza 1.0, 14 a 2.000 pasos).

## Requisitos de hardware

- VRAM estimada: entre 1,0 y 1,4 GB de GPU usando el codificador de texto Solstice Prism 60M en lugar del codificador por defecto (que esta restringido).
- GPU recomendadas: no se especifican modelos concretos; el rango de memoria indicado permite ejecucion en GPU de consumo.
- Cabe en GPU de consumo: si, con el codificador alternativo y el rango de 1,0 a 1,4 GB indicado.
- Opciones de despliegue: `generate.py` del repositorio de Solstice 62M con los flags `--lora` y `--lora-strength`; ComfyUI mediante Pixel Art Nodes.
- Latencia y throughput: no disponibles. La generacion de muestra uso 30 pasos Heun con guidance 4.0.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros adaptadores LoRA de estilo comparables ni de modelos text-to-image de tamano similar.

## Limitaciones y advertencias

- El adaptador solo encaja con los pesos d62-1211 del modelo base; no es compatible con otras releases.
- Por encima de fuerza 1.0 sobreajusta: a 1.25 los sujetos claros se vuelven grises y pierden color.
- Sin la expresion `flat colours` el sombreado del modelo base se mantiene, pero el dibujo cambia en algunos pies de foto (caballero, silla, manchas del champinon); hay que descargar el LoRA para recuperar el sprite original exacto.
- El dibujo cambia ligeramente aunque solo se pretenda cambiar el color: a la misma semilla el caballero adopta otra postura y la silla gira.
- Los sujetos con muchos detalles (armadura del caballero, capa del arquero) se aplanan menos y conservan varios tonos a fuerza 1.0.
- El modelo base no aplana el sombreado solo con las palabras: sin el LoRA, el trigger apenas produce efecto.
- Version experimental (d62-1211) con cero descargas y cero likes en el momento de la consulta; sin garantias de mantenimiento.
- El codificador de texto por defecto esta restringido; es necesario usar el alternativo o completar el acceso.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso correspondientes.
- No hay informacion sobre sesgos, idiomas ni riesgo de alucinacion del modelo base en la documentacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-flat-shade-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
