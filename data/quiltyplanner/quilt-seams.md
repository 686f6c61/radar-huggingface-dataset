# quiltyplanner/quilt-seams

## Resumen

QuiltSeams es una red neuronal pequeña (247.914 parámetros) desarrollada por quiltyplanner que segmenta las costuras de un bloque de quilt a partir de una fotografía cenital del mismo. Además de detectar las líneas de unión entre piezas, clasifica qué parches corresponden al mismo tejido mediante un vector de 8 dimensiones por punto. Se distribuye como paquete Core ML (aproximadamente 0,5 MB) para iOS 17 y macOS 14, y como pesos PyTorch.

El modelo resuelve un problema específico del flujo de trabajo de quien planifica quilts: digitalizar un bloque cosido a mano o a máquina y recuperar su topología de cortes para poder editarlo o replicarlo. Su interés práctico reside en que es lo bastante pequeño para ejecutarse en dispositivo (iPhone o Mac) sin necesidad de servidor, y en que se publica bajo Apache 2.0 con código de entrenamiento y generador sintético de datos reproducibles.

La entrada es una imagen RGB de 96 × 96 píxeles que contiene un único bloque encuadrado, y las salidas son un mapa de bordes de 48 × 48 con dos canales (costura entre parches y cambio de tejido) y un mapa de embeddings de tejido de 24 × 24 con 8 canales. No nombra tipos de bloque ni genera patrones de corte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (detalles de capas no disponibles; clase `BlockNet`) |
| Parámetros totales | 247.914 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 96 × 96 RGB) |
| Tipos de cuantización | no disponible (paquete Core ML de aproximadamente 0,5 MB y pesos PyTorch en coma flotante) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 (código y pesos); fotos de tejido CC0 1.0; la licencia no cubre la marca ni el logotipo Quilty |
| Formato de pesos | Core ML (`.mlpackage` / `.mlmodelc`) y PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo es una red neuronal de segmentación de imagen de tamaño muy reducido: 247.914 parámetros que caben en un paquete Core ML de unos 0,5 MB. La implementación de referencia está en `model.py` del repositorio de GitHub, con la clase `BlockNet`. No se han publicado en la información disponible los detalles de capas, bloques residuales ni operaciones de muestreo.

El entrenamiento parte de pesos aleatorios y se realiza íntegramente sobre datos sintéticos: 131.072 imágenes renderizadas durante cinco pasadas. No se emplearon fotografías reales de bloques de quilt. Los datos se generan combinando unos 12.000 diseños de bloque construidos geométricamente (cuadrículas, triángulos, tiras, estrellas de ocho puntas, hexágonos, abanicos y curvas), 3.000 estampados procedurales (flores, puntos, rayas, cuadros tartán y marmolado) y texturas de tejido extraídas de 72 fotografías CC0 de Poly Haven y ambientCG. El renderizador añade relieve de costura, líneas de acolchado, arrugas, sombras, inclinación de cámara, ruido y compresión JPEG. En un Mac con M2 Pro, el renderizado tarda unos 2,5 minutos y el entrenamiento unos 13.

## Capacidades

- Segmentación de costuras entre parches de un bloque de quilt a partir de una imagen cenital.
- Detección separada de cambios de tejido frente a costuras entre parches del mismo tejido: el canal 0 de `boundaries` marca costuras y el canal 1 marca cambios de tela.
- Representación de identidad de tejido mediante embeddings de 8 dimensiones por punto (`fabrics`, 1 × 8 × 24 × 24), con producto escalar cercano a 1 para puntos del mismo tejido.
- Inferencia en dispositivo mediante Core ML en iOS 17 y macOS 14.
- Ejecución en PyTorch con CPU (carga con `torch.load(..., map_location="cpu", weights_only=True)`).
- No soporta generación de texto, tool calling, agentes, capacidades multilingües ni visión general fuera del dominio de quilts.

## Casos de uso

- Digitalización de bloques de quilt desde el móvil: el usuario fotografía un bloque cenital, recorta el encuadre a un cuadrado, lo redimensiona a 96 × 96 y la app obtiene el mapa de costuras y de tejidos para reconstruir la topología del bloque en el planificador.
- Planificación en la app Quilty (iPhone): integración directa como modelo Core ML para identificar qué parches comparten tejido y así agrupar piezas en la lista de corte.
- Reconstrucción de bloques heredados: recuperar el diseño de un bloque cosido antiguo a partir de una foto para poder rehacerlo con telas nuevas, usando la salida de cambios de tejido para separar las piezas originales.
- Organización de inventario de tejidos: comparar los embeddings `fabrics` entre distintos bloques o entre parches de un mismo bloque para saber si dos trozos provienen del mismo estampado.
- Herramientas de documentación de proyectos de costura: generar automáticamente un diagrama de costuras superpuesto a la foto original (el ejemplo en Swift dibuja las costuras sobre la imagen).
- Preprocesado para búsqueda de patrones: usar el mapa binario de costuras como índice para recuperar el bloque original dentro de un catálogo de diseños generados geométricamente.
- Experimento de aprendizaje con datos sintéticos: reutilizar el pipeline `seams.data` / `seams.train` para entrenar segmentadores de dominio específico con 12.000 diseños y 3.000 estampados generados proceduralmente.
- Validación de calidad de costura en producción artesanal: detectar si un bloque cosido coincide topológicamente con el patrón planificado comparando la máscara predicha con la máscara esperada.

## Benchmarks y rendimiento

Evaluado sobre 924 imágenes renderizadas por conjunto, con planes de corte y estampados no vistos en entrenamiento. Una línea predicha cuenta como correcta si cae a menos de una celda de la rejilla de 48 × 48.

| Condición | Costuras, F1 | Cambios de tejido, F1 | Mismo o distinto tejido |
|---|---:|---:|---:|
| Condiciones habituales | 97,4 % | 97,0 % | 89,0 % |
| Inclinación fuerte, sombras y mal encuadre | 96,4 % | 96,3 % | 87,1 % |

La última columna es la media de la proporción de pares de puntos juzgados correctamente, para pares sobre el mismo tejido y sobre tejidos distintos. El autor advierte de que no dispone de fotografías reales con costuras anotadas manualmente, por lo que no hay una cifra equivalente para fotografías y espera que sea inferior.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos; la inferencia cabe en cualquier dispositivo con CPU, dado el tamaño de 247.914 parámetros y el paquete Core ML de aproximadamente 0,5 MB.
- GPU recomendadas: no requiere GPU. Funciona en CPU en iPhone, iPad y Mac mediante Core ML, y en CPU con PyTorch.
- Cabe en cualquier GPU de consumo, incluso integradas; el cuello de botella no es el modelo sino el preprocesado de la imagen.
- Opciones de despliegue: Core ML (`xcrun coremlcompiler compile QuiltSeams.mlpackage .`), Swift con el ejemplo `Example/main.swift`, y PyTorch con `BlockNet` y `quilt-seams.pt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tamaño).
- Latencia y throughput: no disponibles en la información proporcionada.
- Entrenamiento: el autor reporta unos 2,5 minutos de renderizado y unos 13 minutos de entrenamiento en un Mac con M2 Pro; recomienda reducir el número de workers en máquinas con menos de 16 GB de RAM porque el renderizado mantiene cinco copias del generador en memoria.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. La categoría (segmentación de costuras de bloques de quilt, 247.914 parámetros, licencia Apache 2.0, distribución Core ML) no tiene alternativas de referencia publicadas en los datos disponibles.

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| QuiltSeams | 247.914 | 96 × 96 RGB | Apache 2.0 | Core ML y PyTorch |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Un solo bloque por imagen y visto desde arriba; una foto de un quilt completo debe recortarse antes.
- Los estampados grandes pueden confundirse con costuras, y una costura entre dos parches del mismo tejido puede no detectarse en el canal 1.
- A 96 × 96 píxeles, los parches más estrechos que aproximadamente el 2 % del bloque desaparecen.
- No se entrenó con aplicaciones de apliqué, bordados ni colchas locas (crazy quilts).
- Todas las métricas proceden de imágenes renderizadas; no hay evaluación con fotografías reales anotadas manualmente y el rendimiento real será previsiblemente inferior.
- El modelo no nombra tipos de bloque ni produce patrones de corte.
- Sin datos de sesgos demográficos al no tratar personas ni texto; el sesgo relevante es de dominio (solo quilts generados con el renderizador del autor).
- La licencia Apache 2.0 cubre código y pesos y no incluye la marca ni el logotipo Quilty; las texturas de tejido son CC0 1.0.
- El paquete Core ML requiere iOS 17 o macOS 14 como mínimo.

## Enlaces

- Hugging Face: https://huggingface.co/quiltyplanner/quilt-seams
- Repositorio GitHub: https://github.com/quiltyplanner/quilt-seams
- Ejemplo Swift: https://github.com/quiltyplanner/quilt-seams/blob/f4417c71fbd1ce3501cdb803728842e57624fafb/Example/main.swift
- Generador de diseños de bloque: https://github.com/quiltyplanner/quilt-seams/blob/f4417c71fbd1ce3501cdb803728842e57624fafb/seams/layouts.py
- Generador de estampados: https://github.com/quiltyplanner/quilt-seams/blob/f4417c71fbd1ce3501cdb803728842e57624fafb/seams/prints.py
- Fuentes de texturas: https://github.com/quiltyplanner/quilt-seams/blob/f4417c71fbd1ce3501cdb803728842e57624fafb/data/textures/sources.json
- Renderizador: https://github.com/quiltyplanner/quilt-seams/blob/f4417c71fbd1ce3501cdb803728842e57624fafb/seams/render.py
- Sitio del proyecto Quilty: https://quiltyplanner.com/
