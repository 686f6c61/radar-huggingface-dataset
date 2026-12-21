# psukhopompos/pingo-v3

## Resumen

Pingo v3 es un conjunto de pesos de visión por computador para la aplicación `conta-breja` (Pingo), desarrollada por el usuario psukhopompos. Resuelve un problema muy concreto: la detección e identificación de SKUs de bebidas en frigoríficos de bares brasileños, incluyendo botellas, latas, packs de seis y fardos de doce unidades de agua. Se publica como pesos abiertos bajo licencia MIT para su uso desde el repositorio de código del autor.

El sistema es un pipeline de dos etapas: un detector YOLO26s ajustado (sin NMS, con STAL) que localiza cuatro clases de objetos, y una cabeza de proyección Sub-Center ArcFace que identifica 28 SKUs a partir de características multimodales (DINOv3, SigLIP2 e histograma de color). No es un modelo de lenguaje: no genera texto ni razona, sino que produce cajas delimitadoras y etiquetas de producto.

Su relevancia radica en ser un ejemplo de modelo de visión especializado, ligero y desplegable en local (unos 22 MB de pesos en total), orientado a inventario minorista con un flujo human-in-the-loop para calibrar marcas o frigoríficos no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector YOLO26s (NMS-free, STAL) + cabeza Sub-Center ArcFace sobre DINOv3 384d, SigLIP2 768d e histograma de color 64d proyectados a 256d |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica; etiquetas y SKUs orientados a pt-br |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), cargados mediante la librería `ultralytics` y `huggingface_hub` |

## Arquitectura y entrenamiento

La etapa 1 es un detector YOLO26s ajustado con detección sin NMS y STAL, con cuatro clases: `bottle`, `can`, `pack_6x` y `fardo_12x` (~19 MB). La etapa 2 es una cabeza de proyección Sub-Center ArcFace (~2.9 MB) que combina embeddings de DINOv3 (384 dimensiones), SigLIP2 (768 dimensiones) y un histograma de color de 64 dimensiones, proyectados a un espacio de 256 dimensiones para clasificar 28 SKUs.

El entrenamiento se realizó sobre 1.278 imágenes (1.200 sintéticas y 26 reales etiquetadas por un modelo profesor y sobremuestreadas 3 veces), con 44.084 instancias etiquetadas: 21.655 botellas, 20.528 latas, 1.158 packs de seis y 743 fardos de doce. La métrica interna reportada en `sku_arcface_v3_metrics.json` es top-1 = 1,0 y macro-F1 = 1,0 sobre 253 recortes de validación interna de 28 SKUs, aunque el propio autor advierte que se trata de una partición en distribución y no debe extrapolarse a frigoríficos, iluminaciones o marcas nuevas.

## Capacidades

- Detección de objetos en cuatro clases: botellas, latas, packs de seis y fardos de doce.
- Identificación de SKU en 28 clases de bebidas mediante reconocimiento de producto.
- Detección sin NMS (YOLO26s) que simplifica el postprocesado.
- Extracción de características multimodales (visual semántica con DINOv3 y SigLIP2, más información de color).
- Ejecución local con latencia de aproximadamente 1,3 s por foto en Apple M2 con MPS en caliente.
- Integración con aplicación PWA y flujo human-in-the-loop para calibrar productos no vistos.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Inventario de frigoríficos de bar: el pipeline detecta y cuenta botellas, latas y packs en una foto del frigorífico, devolviendo el stock por SKU; es adecuado por su latencia baja y su especialización en este dominio.
- Reposición automática en hostelería: integrado en la PWA de Pingo, el modelo permite al personal fotografiar el frigorífico y obtener una lista de faltantes para reponer antes del servicio.
- Auditoría de stock en retail minorista: la detección por clases y la identificación por SKU permiten generar informes de inventario a partir de imágenes sin infraestructura en la nube.
- Control de mermas y caducidad: al identificar SKU y cantidades, se puede cruzar con fechas de entrada para detectar productos próximos a caducar.
- Verificación de planogramas: comprobar que las marcas y formatos presentes en el frigorífico coinciden con el planograma acordado con el distribuidor.
- Prototipado rápido de visión en retail: al ser pesos ligeros (~22 MB) y de licencia MIT, sirven como base para experimentar con detección e identificación de productos en otros mercados.
- Análisis de surtido en puntos de venta: agregar detecciones de múltiples fotos para estimar la cuota de presencia de cada marca en una muestra de bares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas internas de validación de la etapa 2: top-1 = 1,0 y macro-F1 = 1,0 sobre 253 recortes de 28 SKUs, que deben interpretarse como una partición en distribución. La latencia end-to-end de las etapas 1 y 2 es de aproximadamente 1,3 s por foto en Apple M2 con MPS en caliente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos (~22 MB en total) es esperable que quepa en cualquier GPU con unos pocos GB de VRAM, aunque no se publica una cifra concreta.
- GPU recomendadas: no disponible; el autor reporta pruebas en Apple M2 con MPS.
- Compatibilidad con GPU de consumo: previsiblemente sí en cualquier GPU de consumo moderna, dado el tamaño reducido de los pesos, aunque no se documenta.
- Opciones de despliegue: librería `ultralytics` (carga de `.pt`), descarga vía `huggingface_hub`, e integración en la PWA de Pingo mediante `detector.py` y `sku_engine.py`.
- Latencia y throughput estimados: ~1,3 s por foto en Apple M2 MPS en caliente; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pingo v3 (YOLO26s + ArcFace) | Detección + identificación de SKU | No disponible (~22 MB de pesos) | No aplica | Métricas internas top-1 = 1,0 en 253 recortes | MIT | Hugging Face y GitHub |
| YOLOv8 / YOLO11 (Ultralytics) | Detección de objetos genérica | No disponible | No aplica | Benchmarks públicos COCO | AGPL-3.0 / comercial | Ultralytics y Hugging Face |
| DINOv2 / DINOv3 | Embeddings visuales auto-supervisados | No disponible | No aplica | Benchmarks públicos de clasificación y segmentación | Apache-2.0 / MIT según variante | Hugging Face |
| SigLIP 2 | Embeddings visión-lenguaje | No disponible | No aplica | Benchmarks públicos de recuperación y clasificación | Apache-2.0 | Hugging Face |

Pingo v3 se diferencia de los modelos genéricos por estar especializado en un dominio concreto (bebidas en frigoríficos de bar brasileños) y por combinar detección e identificación de SKU en un pipeline ligero. No se dispone de una comparativa cuantitativa frente a estos modelos en el mismo conjunto de datos.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento usa mayoritariamente imágenes sintéticas (1.200 de 1.278) y solo 26 imágenes reales, lo que puede introducir sesgo hacia el dominio sintético.
- Riesgo de alucinación: no aplica como modelo generativo, pero la identificación de SKU puede fallar en marcas, iluminaciones o frigoríficos no vistos; el autor recomienda calibrar con el banco de prototipos human-in-the-loop de la aplicación.
- Limitaciones de contexto o idioma: no aplica contexto; las etiquetas y SKUs están orientados a pt-br y a un catálogo de 28 productos.
- Restricciones de licencia: MIT permite uso comercial, pero los modelos base subyacentes (YOLO26s, DINOv3, SigLIP2) pueden tener sus propias licencias que conviene revisar antes de un despliegue comercial.
- Caveats para producción: las métricas top-1 = 1,0 proceden de una partición interna en distribución y no deben tomarse como rendimiento esperado en producción; no se incluyen fotos de clientes ni de bares en el repositorio; el tamaño del repositorio aparece como 0,0 GB en la ficha de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/psukhopompos/pingo-v3
- Repositorio de código y PWA: https://github.com/psukhopompos/pingo
- Discord de builders: https://discord.gg/47StyB2WFs
