# svoic/kantu-shixiang

## Resumen

Kantu Shixiang v3 (看图识象, "mirar la imagen y reconocer las imágenes") es un modelo pequeño de clasificación de imágenes multi-etiqueta desarrollado por svoic. Resuelve un problema muy concreto: reconocer 121 tipos de "imágenes" (物象) habituales en la poesía clásica china —montañas, ríos, flores, aves, personas, barcos, puentes, pabellones— en fotografías y, sobre todo, en pintura clásica china, además de clasificar el medio (foto, óleo, grabado, dibujo, acuarela, tinta china) e indicar de forma gruesa en qué zona de la imagen aparece cada objeto.

La versión 3 es relevante porque corrige la principal debilidad de la v2: su cabeza de clasificación se había entrenado solo con fotografías y fallaba estrepitosamente sobre pintura antigua (puentes, pabellones y barcos casi no se detectaban, y había falsos positivos de figuras humanas). Para ello incorpora 3.347 bloques de pintura etiquetados a mano por dos anotadores y reentrena, además de la cabeza, el propio codificador de imagen (Mitsua Japanese CLIP ViT-B/16), con destilación de características sobre fotografías para no degradar el rendimiento en foto.

Arquitectura CLIP ViT-B/16 con una cabeza multi-instancia sobre 5 o 10 vistas, en total unos 87,4 millones de parámetros y un runtime de 0,17 GB en fp16. Se distribuye en ONNX para inferencia ligera, con licencia CC BY-SA 4.0, y está pensado para etiquetado y catalogación de patrimonio artístico, no como modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 (codificador de imagen) + cabeza de clasificación multi-instancia sobre 5 o 10 vistas |
| Parametros totales | ~87,4 M (86,4 M codificador + 1,01 M cabeza de imágenes + 4,6 K cabeza de medio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | fp16 (runtime de 0,17 GB); el repo incluye ONNX |
| Idiomas soportados | zh, en (etiquetas y vocabulario) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (`encoder.safetensors`, fp16, 165 MB), `head.pt` (3,9 MB), ONNX, `zs_text.npz`, `thresholds.json` |

## Arquitectura y entrenamiento

El modelo parte del codificador de imagen de Mitsua Japanese CLIP ViT-B/16 (ELAN MITSUA Project / Abstract Engine, CC BY-SA 4.0), que se ha microajustado en este proyecto. Cada imagen se divide en 5 vistas: la imagen completa redimensionada a 224×224 y sus cuatro cuadrantes de un resize a 448×448. En modo ventana deslizante se añaden 5 ventanas de 224 con paso 112, formando una rejilla de 3×3 de nueve ventanas que, junto con la imagen completa, dan 10 vistas. Cada vista pasa por el codificador y produce un vector de 768 dimensiones; la cabeza asigna 121 puntuaciones por vista, se toma el máximo entre vistas como puntuación de la imagen y la vista del máximo como posición. La clasificación de medio y las reglas zero-shot usan solo la vista de imagen completa.

El microajuste del codificador descongela las 12 capas del ViT, la normalización final y la proyección (85,6 M parámetros), entrenados junto con la cabeza (1,01 M). Cada paso mezcla 16 bloques de pintura juzgados por humanos (BCE con máscara solo sobre las clases juzgadas), 8 bloques de pintura solo para la cabeza de medio y 24 fotografías (BCE de dos niveles de etiquetas de imágenes más medio). Las características de todas las fotografías se destilan por similitud coseno contra el codificador original con peso 5, que es el mecanismo principal para evitar la regresión en foto. Aumentación: desplazamiento aleatorio de la rejilla de cuadrantes a ventana deslizante, volteo horizontal y ligera variación de brillo. Hiperparámetros: learning rate 1e-5 para el codificador y 1e-4 para la cabeza, weight decay 0,05, 800 pasos, validación cada 100 pasos y selección del paso 700 por mAP en pintura; unas 3,9 horas en una DGX Spark.

Los materiales de pintura proceden de 11.999 pinturas de dominio público o CC BY 4.0 (Museo Nacional del Palacio de Taipéi, ColBase, Metropolitan, Cleveland, Smithsonian NMAA, Princeton, Yale y otros) y de sus 210.960 bloques. Los candidatos se preseleccionaron por título museístico y por la incertidumbre de rondas anteriores del modelo; 3.347 bloques en cuatro lotes fueron etiquetados bloque a bloque por dos anotadores humanos en la plataforma SVOIC, sin intervención de ningún modelo de lenguaje o visión-lenguaje. El 20 % de las pinturas (512 pinturas, 1.410 bloques) se reservó para evaluación. En foto se usan 62.500 imágenes de entrenamiento (29.591 etiquetadas) y 5.983 de validación, derivadas de PD12M. Se probaron también variantes descongelando solo las 4 o 8 últimas capas (3.000 pasos), con mAP en pintura en torno a 0,75 en ambos casos: el cuello de botella es la cantidad de material juzgado por humanos, no el número de capas descongeladas.

## Capacidades

- Clasificación multi-etiqueta de 121 clases de imágenes (物象) frecuentes en la poesía clásica china: montañas, ríos, flores, aves, personas, barcos, puentes, pabellones, casas, caballos, bueyes, luna, etc.
- Clasificación de medio en 6 clases: fotografía, óleo, grabado, dibujo, acuarela y pintura china a tinta.
- Localización gruesa de cada objeto detectado mediante la vista (cuadrante o ventana) que obtiene la puntuación máxima.
- Modo de ventana deslizante opcional (10 vistas en lugar de 5) para objetos pequeños: barcos, puentes y aves lejanas, a aproximadamente el doble de coste.
- Etiquetado zero-shot complementario con 19 vectores de texto precalculados del codificador de texto de Mitsua y reglas de umbral.
- Capacidades multilingües limitadas al vocabulario zh/en de las etiquetas.
- No soporta tool calling, agentes, generación de texto, razonamiento multi-paso ni visión generativa: es exclusivamente un etiquetador de imágenes.

## Casos de uso

- Catalogación de patrimonio pictórico: procesar lotes de pinturas chinas de museos y generar metadatos de objetos presentes (barcos, puentes, pabellones, figuras) para enriquecer fichas de catálogo, aprovechando el salto de mAP en pintura de 0,622 a 0,752 respecto a la v2.
- Búsqueda visual en archivos de arte: indexar una colección por las 121 etiquetas de imágenes y permitir consultas del tipo "pinturas con barca y luna" sobre miles de obras, usando la posición devuelta para recortar la región relevante.
- Filtrado y triaje de digitalizaciones: descartar o marcar automáticamente imágenes que no son pintura china (el modelo clasifica el medio con un 99,8 % de acierto en bloques de pintura de validación) antes de pasarlas a pipelines más costosos.
- Anotación asistida para investigadores: preetiquetar bloques de pintura para que anotadores humanos solo confirmen o corrijan, reduciendo el coste de construir corpus como el que se usó para entrenar esta misma versión.
- Análisis de motivos en estudios de literatura e historia del arte: cuantificar la presencia de motivos poéticos (montaña, agua, flor, ave, personaje) en corpus de pintura y relacionarlos con textos, con la ventaja de que el modelo está entrenado solo con material de dominio público u open access.
- Despliegue en entornos con recursos limitados: con 0,17 GB en fp16 y exportación ONNX, puede ejecutarse en CPU o en GPU de consumo para servir una API de etiquetado de baja latencia en un archivo pequeño o una aplicación de escritorio.

## Benchmarks y rendimiento

Datos publicados en la model card, recalculados para todas las versiones sobre el mismo material de evaluación y el mismo código:

| Metrica | v2 (2026-11-03) | v3 (2026-11-08) |
|---|---|---|
| mAP en pintura, hold-out (512 pinturas, 1.410 bloques, 11 clases) | 0,622 | 0,752 (ventana deslizante: 0,766) |
| mAP en regla independiente (480 bloques de pintura china juzgados por Qwen3.6) | 0,557 | 0,687 (ventana deslizante: 0,699) |
| mAP en foto, hold-out (5.983 fotos etiquetadas, 20 clases) | 0,399 | 0,417 |
| Bloques de validación clasificados como pintura china | 94,1 % | 99,8 % |
| Vistas | 5 | 5 o 10 (ventana deslizante) |
| Tamano del runtime | 0,17 GB (fp16) | 0,17 GB (fp16) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ImageNet) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el runtime completo en fp16 ocupa 0,17 GB, por lo que la inferencia cabe holgadamente en cualquier GPU con 1 GB o más de memoria; en CPU es viable para lotes pequeños.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090) es sobredimensionada para el modelo; también funciona en CPU y en aceleradores integrados mediante ONNX Runtime.
- Cabe en GPU de consumo: sí, con enorme margen; también en dispositivos embebidos si se usa la exportación ONNX.
- Opciones de despliegue: ONNX Runtime (formato principal del repo), PyTorch con `encoder.safetensors` y `head.pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificación de imágenes de este tamaño.
- Latencia y throughput: no disponibles en la información proporcionada. El modo de ventana deslizante duplica aproximadamente el coste de inferencia respecto al modo de 5 vistas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / vistas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kantu Shixiang v3 | ~87,4 M | Clasificación multi-etiqueta de 121 imágenes + medio, en pintura china y foto | 5 o 10 vistas | CC BY-SA 4.0 | Hugging Face (ONNX) |
| Mitsua Japanese CLIP ViT-B/16 (modelo base) | ~86 M | CLIP imagen-texto japonés/inglés, zero-shot | 1 vista | CC BY-SA 4.0 | Hugging Face |
| CLIP ViT-B/16 original (OpenAI) | ~150 M | CLIP imagen-texto inglés, zero-shot | 1 vista | MIT | Hugging Face, código abierto |

La comparación directa con CLIP genérico es limitada: Kantu Shixiang está especializado en un vocabulario cerrado de 121 imágenes poéticas chinas y en pintura clásica, mientras que los CLIP generalistas ofrecen zero-shot abierto pero sin clases ni umbrales calibrados para este dominio. No se dispone de datos de benchmarks comparativos con otros etiquetadores de arte en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario está cerrado a 121 clases de imágenes y 6 medios; no reconoce objetos fuera de esa lista ni genera descripciones libres.
- El rendimiento en foto es notablemente inferior al de pintura (mAP 0,417 frente a 0,752 en sus respectivos hold-outs), por lo que no es un detector de objetos generalista.
- La localización es gruesa: solo indica la vista (cuadrante o ventana) donde cae el objeto, no una caja delimitadora precisa.
- El entrenamiento con etiquetas humanas sobre pintura puede heredar sesgos de los anotadores y de la selección de candidatos por título museístico, lo que favorece ciertos motivos y colecciones (Palacio de Taipéi, Met, Cleveland, Smithsonian, Princeton, Yale) frente a otras.
- Riesgo de alucinación entendido como falsos positivos: la v2 ya mostraba falsos positivos de figuras humanas en pintura; la v3 los reduce, pero la model card no publica métricas de precisión y exhaustividad por clase.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribución y a compartir las obras derivadas bajo la misma licencia, lo que puede afectar a productos propietarios que integren el modelo o sus pesos.
- Los datos de entrenamiento se limitan a material de dominio público u open access; no se ha entrenado con imágenes generadas por IA ni con rastreo web, lo que restringe la cobertura a los fondos de esas instituciones.
- No hay información publicada sobre latencia, throughput ni comportamiento en GPU concretas; las estimaciones de despliegue deben validarse en el entorno de destino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/svoic/kantu-shixiang
- Modelo base: https://huggingface.co/Mitsua/mitsua-japanese-clip-vit-b-16
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
