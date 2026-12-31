# Rupert-Griffin12/Naidan-Human-Built-Megastructure

## Resumen

Naidan-Human-Built-Megastructure es un LoRA de generacion de imagenes (text-to-image) publicado por Rupert-Griffin12, especializado en fotografias realistas de megastructuras de ingenieria humana a escala descomunal: presas de marea, radiotelescopios, catedrales goticas, torres de energia solar y monumentos de hormigon. Se distribuye como archivos de un solo peso (diffusion-single-file) en formato safetensors y se integra en ComfyUI mediante un token de activacion, `humanbuiltmegastructure`.

El repositorio incluye dos variantes del adaptador dirigidas a checkpoints distintos: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), con ajustes de muestreo documentados por el autor (8 pasos CFG 1 Euler/simple y 35 pasos CFG 3 er_sde/simple, respectivamente). El modelo no es un modelo base: es un adaptador de bajo rango que se monta sobre checkpoints externos, de ahi que su tamano total de repo sea reducido (0,4 GB).

Su relevancia actual es acotada pero concreta: cubre una estetica muy especifica (arquitectura y obra civil monumental con marcadores de escala) que los checkpoints generalistas suelen resolver mal, y lo hace bajo una licencia propia (mitnc-1.0) con soporte de prompts en chino e ingles. El proyecto esta orientado a un flujo de trabajo artistico y de concept art, no a un uso industrial generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion text-to-image; no es un modelo base. Variantes para Krea 2 y MOSS Image |
| Parametros totales | No disponible (adaptador; el checkpoint base determinara el total) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de difusion; sin ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible de forma explicita; pesos de 16 bits (`bf16`) documentados en los checkpoints de prueba; los archivos son safetensors de un solo peso |
| Idiomas soportados | Chino (zh) e ingles (en) para los prompts |
| Licencia | `mitnc-1.0` (licencia propia del autor, enlazada en el repo; metadatos de HF la clasifican como `other`) |
| Formato de pesos | Safetensors (`diffusion-single-file`); archivos: `humanbuiltmegastructure_krea2--v3486693.safetensors` (234,7 MB) y `humanbuiltmegastructure_moss--v3498674.safetensors` (148,7 MB) |

Otros metadatos: 20 descargas, 1 like, tamano de repositorio 0,4 GB, creado el 2026-12-29 y actualizado el 2026-12-31. No se declara una arquitectura de modelo base concreta, solo el nombre comercial de los checkpoints de prueba (`darkbeast5C_K2T_bf16` para Krea 2 y `pornmasterMoss_mix_v2_bf16` para MOSS Image).

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base, solo indica que se trata de un LoRA montado sobre modelos de difusion de texto a imagen. El adaptador se presenta en dos variantes independientes, una por familia de checkpoint de destino (Krea 2 y MOSS Image), lo que sugiere que el autor entreno o publico pesos distintos para cada base en lugar de un unico adaptador universal.

Tampoco hay datos sobre el conjunto de entrenamiento: el autor indica que los resultados tambien funcionan para estructuras fuera del dataset (presas en arco, torres de refrigeracion, puentes atirantados, campanarios), pero no se especifican numero de imagenes, composicion, resolucion, ni si hubo procesos de RLHF/DPO o ajuste de preferencias (poco habitual en LoRA de difusion). No se documenta ningun mecanismo tecnico destacado como decodificacion especulativa o atencion lineal, porque no aplica a esta familia de modelos.

Los unicos hiperparametros de uso documentados son los muestreos de los ejemplos publicados: para Krea 2, `Euler · simple`, 8 pasos y CFG 1; para MOSS Image, `er_sde · simple`, 35 pasos y CFG 3. Los ejemplos con el simbolo "+" en la model card indican que en esas imagenes se cargaron ademas otros LoRA, pero la intensidad registrada corresponde solo a este archivo (LoRA 1,0).

## Capacidades

- Generacion de imagenes fotorrealistas de obra civil y arquitectura de gran escala: presas de marea, radiotelescopios, catedrales goticas, torres de energia solar, monumentos de hormigon, presas en arco, torres de refrigeracion, puentes atirantados y campanarios.
- Control de detalle constructivo: el autor indica que el modelo reproduce marcas de encofrado, remaches y juntas en hormigon y acero.
- Composicion con marcadores de escala: responde a instrucciones que colocan personas o vehiculos pequenos en primer termino o al fondo para transmitir el tamano de la estructura.
- Prompts bilingues chino-ingles: la model card esta redactada en ambos idiomas y las muestras en Civitai incluyen descripciones en las dos lenguas.
- Integracion con ComfyUI y flujos basados en LoRA, con token de activacion `humanbuiltmegastructure`.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento: es un modelo de difusion pura de texto a imagen.

## Casos de uso

- Concept art de ciencia ficcion: usar `humanbuiltmegastructure,` seguido de una frase con material, estructura y escala, y anadir personas diminutas al fondo para generar propuestas de megastructuras creibles, apropiadas porque el LoRA es especifico de esa estetica y evita el sesgo a escala humana de los checkpoints generalistas.
- Escenarios para cine, videojuegos o ilustracion editorial: generar paisajes con radiotelescopios o presas de marea imposiblemente grandes y luego retocar la escala en postproduccion, aprovechando que el autor documenta parametros de muestreo concretos (8 pasos y CFG 1 en Krea 2; 35 pasos y CFG 3 en MOSS Image) para obtener resultados reproducibles.
- Referencia visual para arquitectura e ingenieria civil: producir imagenes de presas en arco, torres de refrigeracion o puentes atirantados que no estaban en el dataset, tal y como el autor afirma en las notas de Civitai, utiles para anticipar volumetrias sin modelos 3D.
- Moodboards de direccion de arte: combinar este LoRA con otros adaptadores (el autor indica que los ejemplos marcados con "+" llevaban otros LoRA cargados) para explorar variaciones de iluminacion, atmosfera y paleta manteniendo el sujeto megastructural.
- Ilustracion de portada para articulos tecnicos o divulgativos: descripciones en ingles o chino con luz y fondo definidos, generando imagenes de portada coherentes con textos sobre ingenieria a gran escala.
- Exploracion creativa en ComfyUI: el formato diffusion-single-file y el soporte nativo de LoRA permiten cargar el adaptador directamente en ComfyUI junto a los checkpoints base documentados (`darkbeast5C_K2T_bf16`, `pornmasterMoss_mix_v2_bf16`) para iterar rapidamente con distintos samplers (`Euler`, `er_sde`) sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas cuantitativas (FID, CLIP score, preferencias humanas) ni comparaciones numericas con otros LoRA. Solo se ofrecen ejemplos visuales y ajustes de muestreo por version.

## Requisitos de hardware

- VRAM estimada: no disponible para el LoRA en si, ya que los 234,7 MB (Krea 2) o 148,7 MB (MOSS Image) de pesos se suman a la memoria del checkpoint base. La VRAM total vendra determinada por el checkpoint, la resolucion de salida y el modo de cuantizacion de la base, datos que no publica el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no especificada; el autor solo documenta los checkpoints de prueba, uno de los cuales (`pornmasterMoss_mix_v2_bf16`) es un modelo de mezcla en `bf16`, lo que sugiere que el autor trabajo con pesos de 16 bits.
- Opciones de despliegue: ComfyUI (etiqueta y flujo documentados); al ser safetensors de un solo peso, tambien es compatible con otros frontends que carguen LoRA de difusion, aunque el autor solo menciona ComfyUI.
- Latencia y throughput: no disponibles. Como referencia de coste relativo, los ejemplos de Krea 2 usan 8 pasos y los de MOSS Image 35 pasos, lo que se traduce en tiempos de generacion muy distintos segun el checkpoint.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de otros LoRA de megastructuras o de arquitectura monumental que permitan una tabla rigurosa. El autor unicamente enlaza su propia serie tematica dentro de su portafolio (`Naidan`, series `Scenes` y `Landscapes & scale`).

## Limitaciones y advertencias

- Licencia propia (`mitnc-1.0`): no se proporciona el texto de la licencia en la informacion disponible, por lo que las condiciones de uso comercial deben consultarse en el archivo `LICENSE` del repositorio antes de cualquier explotacion en produccion.
- El modelo es un adaptador, no un checkpoint autonomo: no funciona sin cargar antes uno de los modelos base compatibles (variantes especificas para Krea 2 y MOSS Image). Usar la variante Krea 2 sobre un checkpoint MOSS Image, o al reves, no esta respaldado por el autor.
- Escala sensible a los marcadores: el autor advierte explicitamente de que si las personas del prompt se describen como grandes, el efecto de descomunal desaparece; la calidad depende mucho de la redaccion del prompt.
- Cobertura tematica limitada: el LoRA esta entrenado para obra civil y arquitectura; fuera de ese dominio no hay evidencia de buen rendimiento.
- Idiomas: solo chino e ingles documentados; no hay garantia de fidelidad de prompt en castellano.
- Sesgos y alucinacion visual: no se reportan analisis de sesgos. Como modelo de difusion, puede generar detalles constructivos plausibles pero inventados (remaches, juntas o elementos estructurales que no corresponden a una ingenieria real), por lo que no debe usarse como referencia tecnica verificable.
- Trazabilidad de los ejemplos: los checkpoints de prueba citados (`darkbeast5C_K2T_bf16`, `pornmasterMoss_mix_v2_bf16`) son modelos de terceros de los que no se detalla licencia en esta informacion, lo que anade una capa de condiciones a revisar.
- Adopcion muy baja (20 descargas, 1 like, publicacion del 29 de diciembre de 2026): no hay evidencia comunitaria de estabilidad ni de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Human-Built-Megastructure
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Human-Built-Megastructure/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Human-Built-Megastructure/blob/main/SHA256SUMS.txt
- Descarga Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Human-Built-Megastructure/resolve/main/humanbuiltmegastructure_krea2--v3486693.safetensors?download=true
- Descarga MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Human-Built-Megastructure/resolve/main/humanbuiltmegastructure_moss--v3498674.safetensors?download=true
- Portafolio, seccion Scenes: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Portafolio, Landscapes & scale: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-landscape
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3063064
- Version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3486693
- Version MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3498674
- Ficha en Civitai: https://civitai.com/models/3063064
- Version Krea 2 en Civitai: https://civitai.com/models/3063064?modelVersionId=3486693
- Version MOSS Image en Civitai: https://civitai.com/models/3063064?modelVersionId=3498674
- Muestras en Civitai: https://civitai.com/images/151708614 · https://civitai.com/images/151708333 · https://civitai.com/images/151708693 · https://civitai.com/images/150035602 · https://civitai.com/images/150035603
