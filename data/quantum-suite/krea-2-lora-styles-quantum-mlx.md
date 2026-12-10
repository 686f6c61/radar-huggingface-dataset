# quantum-suite/Krea-2-LoRA-Styles-Quantum-MLX

## Resumen

Krea-2-LoRA-Styles-Quantum-MLX es un paquete de nueve adaptadores LoRA de estilo para el modelo de generacion de imagenes Krea 2 Turbo, empaquetados y renombrados por el autor quantum-suite para su uso con Apple Silicon mediante la libreria MLX. No se trata de un modelo base, sino de una coleccion de pesos de adaptacion (rank 32, precision bf16, 234,7 MB por estilo) que se aplican sobre `krea/Krea-2-Turbo` para conferir a las imagenes generadas una estetica concreta: anime retro, tarot vintage, acuarela Art Deco, tinta monocroma, entre otras.

El modelo resuelve un problema practico de distribucion: los LoRA originales publicados por Krea estan en F32 y con nombres de modulo propios de PyTorch/diffusers, mientras que este paquete los convierte a bf16 y renombra las claves para que encajen en el motor de Quantum Image Studio sobre MLX. El repositorio ocupa 2,2 GB e incluye un manifiesto (`quantum-model.json`) con tamanos y SHA-256 de cada fichero, ademas de 18 imagenes de previsualizacion renderizadas por Krea sobre Turbo.

La relevancia es acotada pero clara: permite a usuarios de Mac con chip Apple Silicon aplicar estilos de Krea 2 Turbo sin salir del ecosistema MLX, con verificacion de integridad criptografica y trazabilidad de cada LoRA hasta su repositorio upstream. La licencia es la Krea 2 Community License v.1, con restricciones comerciales y obligacion de mantener los mecanismos de filtrado y marca de procedencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre Krea 2 Turbo; el base es un modelo de difusion text-to-image (arquitectura del base no detallada en la informacion disponible) |
| Parametros totales | No disponible (adaptadores LoRA: rank 32, 234,7 MB por estilo, 2,1 GB los nueve) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | Pesos LoRA en bf16; sin cuantizacion adicional aplicada por el autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Krea 2 Community License v.1 (`krea-2-community-license`) |
| Formato de pesos | safetensors (bf16, un fichero por estilo en `native/lora/.safetensors`) |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: son adaptadores LoRA de rango 32 derivados de los LoRA oficiales de Krea para Krea 2 Turbo. El autor realiza dos transformaciones sobre los pesos upstream: conversion de F32 a bf16 y renombrado de claves desde el esquema `transformer.<module>.lora_A/B.weight` al esquema de modulos del motor Quantum Image Studio. No hay cuantizacion, no se fusionan los adaptadores en el modelo base y no se aplica fine-tuning adicional.

Cada uno de los nueve estilos se distribuye como un unico fichero safetensors y se activa mediante una frase disparadora incluida en el prompt (por ejemplo, `Purple retro anime style` o `vintage tarot style`). El repositorio documenta la procedencia de cada LoRA con repositorio upstream, revision, SHA-256 del original F32 y SHA-256 del bf16 almacenado, lo que permite auditar la integridad y la correspondencia con la version publicada por Krea. Los renders de previsualizacion son los originales de Krea sobre Turbo (8 pasos, guidance 0, peso LoRA 1.0), no re-renderizados por el autor.

## Capacidades

- Generacion de imagenes text-to-image con estilos artisticos predefinidos sobre Krea 2 Turbo.
- Nueve estilos disponibles: anime retro, neon drip, desenfoque de puesta de sol, tarot vintage, ventana lluviosa, pincel oscuro, matriz de puntos, dibujo infantil y acuarela suave.
- Control de estilo mediante frase disparadora en el prompt y peso LoRA ajustable (1.0 por defecto).
- Integracion nativa con MLX y Apple Silicon a traves de Quantum Image Studio.
- Verificacion de integridad mediante manifiesto con SHA-256 por fichero.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada; es exclusivamente generacion de imagen.

## Casos de uso

- Ilustracion editorial con estetica anime retro: aplicar el LoRA `Purple retro anime style` sobre Krea 2 Turbo para generar portadas o ilustraciones de articulos con un look coherente en toda la serie, manteniendo el mismo peso y prompt base.
- Diseno de cartas y material esoterico: el estilo `vintage tarot style` permite producir barajas ilustradas o carteles con una estetica consistente sin entrenar un modelo propio.
- Fondos y texturas para interfaces: `Textured abstract style` (neon drip) y `ethereal motion blur style` generan fondos abstractos reutilizables en webs y presentaciones.
- Prototipado rapido en Mac: desarrolladores con Apple Silicon pueden iterar estilos localmente en Quantum Image Studio sin GPU dedicada ni entorno PyTorch, gracias al formato MLX y a los pesos bf16.
- Material educativo y libros infantiles: el estilo `naive expressive sketch style` (dibujo infantil) sirve para ilustrar cuentos o fichas escolares con un trazo adecuado al publico.
- Ilustracion botanica y decorativa: `Art Deco watercolor style` y `monochrome ink wash style` cubren necesidades de ilustracion tradicional digitalizada para merchandising o decoracion.
- Verificacion de cadena de custodia en pipelines creativos: el manifiesto con SHA-256 y la tabla de procedencia permiten auditar que el LoRA usado corresponde exactamente a la version upstream de Krea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible para el modelo base; los adaptadores LoRA ocupan 234,7 MB por estilo (2,1 GB los nueve) y se cargan junto al base.
- GPU: disenado para Apple Silicon (MLX); no se documentan requisitos para GPU NVIDIA o AMD en esta ficha.
- Cabe en consumer GPU: el paquete esta orientado a equipos Mac con chip Apple Silicon; no se especifica el consumo de memoria del modelo base Krea 2 Turbo.
- Despliegue: Quantum Image Studio (parte de Quantum Suite) sobre MLX. No es compatible directamente con diffusers ni PyTorch; para otras herramientas el autor remite a los LoRA originales de Krea.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-LoRA-Styles-Quantum-MLX | LoRA de estilo sobre Krea 2 Turbo, formato MLX | rank 32, 234,7 MB por estilo | No aplica | Krea 2 Community License v.1 | Hugging Face (quantum-suite) |
| LoRA originales de Krea (p. ej. `krea/Krea-2-LoRA-retroanime`) | LoRA de estilo en F32, formato PyTorch/diffusers | rank no detallado | No aplica | Krea 2 Community License v.1 | Hugging Face (krea) |
| Krea 2 Turbo (modelo base) | Modelo de difusion text-to-image | No disponible | No aplica | Krea 2 Community License v.1 | Hugging Face (krea) |

La diferencia principal frente a los LoRA originales es el formato (bf16 y claves renombradas para MLX) y el empaquetado conjunto de nueve estilos con manifiesto de integridad. No se dispone de datos de rendimiento comparativo entre ambas versiones.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Krea 2 Turbo como base y el motor Quantum Image Studio para aplicarse; no es drop-in para diffusers ni PyTorch.
- Licencia restrictiva: uso comercial solo permitido si los ingresos anuales de la empresa son inferiores a 1 millon de USD; por encima se necesita licencia enterprise de Krea.
- Obligacion de respetar la politica de uso aceptable de Krea y de no eliminar ni eludir los mecanismos de procedencia o marca de agua.
- El filtro de contenido de Krea 2 Turbo (seccion 4.2 de la licencia) se aplica a todas las imagenes generadas con estos LoRA.
- Necesidad de declarar que las salidas son generadas por IA cuando la ley lo exija.
- No es un lanzamiento oficial de Krea ni esta respaldado por la compania.
- Solo soporta prompts en ingles.
- Riesgo de alucinacion visual y de artefactos propios del modelo base; no se documentan sesgos especificos en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quantum-suite/Krea-2-LoRA-Styles-Quantum-MLX
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia (PDF): https://huggingface.co/quantum-suite/Krea-2-LoRA-Styles-Quantum-MLX/blob/main/LICENSE.pdf
- Politica de uso de Krea 2: https://www.krea.ai/krea-2-use-policy
- LoRA upstream retro anime: https://huggingface.co/krea/Krea-2-LoRA-retroanime
- LoRA upstream neon drip: https://huggingface.co/krea/Krea-2-LoRA-neondrip
- LoRA upstream sunset blur: https://huggingface.co/krea/Krea-2-LoRA-sunsetblur
- LoRA upstream vintage tarot: https://huggingface.co/krea/Krea-2-LoRA-vintagetarot
- LoRA upstream rainy window: https://huggingface.co/krea/Krea-2-LoRA-rainywindow
- LoRA upstream dark brush: https://huggingface.co/krea/Krea-2-LoRA-darkbrush
- LoRA upstream dot matrix: https://huggingface.co/krea/Krea-2-LoRA-dotmatrix
- LoRA upstream kids drawing: https://huggingface.co/krea/Krea-2-LoRA-kidsdrawing
