# tysirai/ViT-L-IN21k-IDRiD-DR

## Resumen

ViT-L-IN21k-IDRiD-DR es un clasificador de imágenes médicas para la gradación de retinopatía diabética (escala 0 a 4 del dataset IDRiD), publicado por TysirAI bajo el identificador `tysirai/ViT-L-IN21k-IDRiD-DR`. No es un modelo entrenado de cero: reutiliza como encoder congelado el ViT-Large/16 preentrenado en ImageNet-21k y ajustado en ImageNet-1k de la librería timm (`vit_large_patch16_224.augreg_in21k_ft_in1k`), y le añade una cabeza lineal de clasificación multiclase.

El interés técnico está en su enfoque de "recipe probe": el encoder no se modifica y la cabeza es una regresión logística de scikit-learn ajustada sobre las 413 imágenes del split oficial de entrenamiento de IDRiD, con la estandarización de características plegada dentro de la cabeza. El modelo se distribuye como un grafo `hosted` de la librería `tysirai` que descarga los pesos del encoder desde el repositorio de timm en un commit fijado y verifica su SHA-256; la carpeta del modelo solo contiene la cabeza lineal.

Es relevante como ejemplo de reproducibilidad y trazabilidad en modelos médicos de código abierto: linaje completo, commits fijados, licencias separadas por código, pesos y datos, y métricas publicadas sobre el split de test. Su rendimiento es modesto (kappa cuadrático 0,536), lo que lo sitúa como línea base de investigación más que como herramienta clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large, patch 16, resolución 224) con cabeza lineal de clasificación |
| Parametros totales | no disponible (el encoder ViT-L se carga desde timm; la cabeza lineal es de tamaño reducido) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: términos de acceso de ImageNet y CC-BY-4.0 (IDRiD) |
| Formato de pesos | safetensors (encoder desde timm; la carpeta del modelo contiene solo la cabeza lineal) |

## Arquitectura y entrenamiento

El encoder es un Vision Transformer Large con parches de 16x16 y entrada de 224x224, preentrenado en ImageNet-21k y posteriormente ajustado en ImageNet-1k según el trabajo de Steiner et al. ("How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers", TMLR 2022). Este encoder se mantiene congelado durante todo el ajuste al dominio médico.

Sobre las características extraídas se ajusta una regresión logística multiclase (scikit-learn) con estandarización de características plegada en la cabeza, parámetro de regularización C = 0,1, entrenada con las 413 imágenes del split oficial de entrenamiento de IDRiD. Como ese split no incluye validación, C se seleccionó mediante kappa cuadrático sobre 41 de esas imágenes con semilla 0. La receta está documentada en `src/tysirai/packs/retina/recipes/vitl-in21k-idrid-dr-v1.yaml`. No se aplica RLHF, DPO ni ajuste fino del encoder.

## Capacidades

- Clasificación multiclase de imágenes de fondo de ojo en 5 grados de retinopatía diabética (0 a 4) según IDRiD.
- Salida de logits (`cls:logits`), probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`).
- Entrada por lotes: el tensor de entrada es `images` de tipo imagen y las salidas tienen dimensión de batch B.
- No soporta texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- Inferencia determinista con tolerancias de fidelidad declaradas (atol 0,01 en logits y 0,001 en probabilidades).
- Carga verificada del encoder externo mediante SHA-256 y commit fijado.

## Casos de uso

- Línea base de investigación en gradación de retinopatía diabética: permite comparar arquitecturas o estrategias de ajuste contra un punto de referencia reproducible con métricas publicadas (kappa 0,536) sobre el protocolo `retina/idrid-dr@v1`.
- Evaluación de técnicas de probing lineal: al mantener el encoder congelado y usar una regresión logística, sirve para medir cuánta información de grado de retinopatía está ya presente en las características de un ViT preentrenado en ImageNet.
- Docencia y prototipado de pipelines médicos: el código de carga (`tysirai.load("hf://tysirai/ViT-L-IN21k-IDRiD-DR@v1")`) y el esquema de entradas y salidas documentado facilitan montar demos de clasificación de imágenes médicas sin entrenar desde cero.
- Auditoría de reproducibilidad en modelos médicos: el linaje con commits fijados, la verificación SHA-256 y la separación de licencias por artefacto lo convierten en un caso de estudio de trazabilidad.
- Filtrado previo en conjuntos de datos de retina: puede usarse para etiquetar de forma aproximada imágenes de fondo de ojo en exploraciones preliminares, siempre con revisión humana posterior.
- Comparación de coste computacional: al reutilizar el encoder de timm sin copiarlo, ilustra un patrón de distribución de modelos donde solo se publica la cabeza y se delega el encoder a su repositorio original.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de IDRiD (protocolo `retina/idrid-dr@v1`):

| Metrica | Valor |
|---|---|
| Kappa cuadratico | 0,536 (intervalo del 95 %: 0,383 a 0,663) |
| Accuracy | 0,505 |
| Balanced accuracy | 0,379 |
| Macro F1 | 0,380 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El encoder ViT-Large/16 en precisión estándar suele requerir del orden de 1,2 GB de pesos, pero este dato no está confirmado en la ficha del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería `tysirai` con `tysirai.load("hf://tysirai/ViT-L-IN21k-IDRiD-DR@v1")`; el encoder subyacente es un modelo de timm (`vit_large_patch16_224.augreg_in21k_ft_in1k`), por lo que también podría cargarse con timm, aunque la cabeza lineal se distribuye solo en el formato de TysirAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el propio encoder base de timm (`vit_large_patch16_224.augreg_in21k_ft_in1k`) comparte arquitectura y pesos con este modelo, pero está entrenado para clasificación genérica de ImageNet-1k (1000 clases) y no para gradación de retinopatía diabética; su licencia también es Apache-2.0. No se han encontrado en la información disponible otros clasificadores de retinopatía diabética comparables con métricas publicadas.

## Limitaciones y advertencias

- Uso exclusivamente de investigación; la model card indica explícitamente que no es apto para diagnóstico.
- Rendimiento limitado: accuracy de 0,505 y balanced accuracy de 0,379 sobre el split de test, con un intervalo de confianza amplio en kappa cuadrático (0,383 a 0,663).
- Entrenado con solo 413 imágenes, lo que limita la generalización y aumenta el riesgo de sobreajuste a la distribución de IDRiD.
- El encoder está congelado y preentrenado en imágenes naturales (ImageNet), no en imágenes médicas, lo que puede penalizar la sensibilidad a lesiones sutiles de retina.
- Sesgos conocidos: no disponibles en la información proporcionada; cabe esperar sesgos heredados de ImageNet y de la composición demográfica de IDRiD.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas con alta confianza en grados intermedios.
- Restricciones de licencia: código y pesos bajo Apache-2.0, pero los datos de entrenamiento están sujetos a los términos de acceso de ImageNet y a CC-BY-4.0 (IDRiD), lo que puede condicionar el uso comercial derivado.
- La carpeta del modelo no contiene los pesos del encoder: la inferencia depende de la disponibilidad del repositorio de timm en el commit fijado y de la verificación SHA-256.
- No hay información sobre cuantización, idiomas ni contexto porque el modelo es exclusivamente de visión.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-IDRiD-DR
- Encoder original en timm: https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Pesos del encoder (commit fijado): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k/resolve/0930ab3308b84cb2ae091a4a80703c459412a4c7/model.safetensors
- Código original de Vision Transformer: https://github.com/google-research/vision_transformer
- Paper de referencia: Steiner et al., How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers, TMLR 2022
