# PotatoForge/minimax-h3-mini-loras-experiments

## Resumen

Este repositorio no contiene un modelo de lenguaje generativo, sino un conjunto de adaptadores LoRA experimentales de baja categoría (rank 1 y rank 4) derivados de LoRAs de vídeo y audio para MiniMax H3, un modelo de generación de vídeo con audio. Lo publica el usuario PotatoForge bajo la licencia comunitaria de MiniMax H3 y los archivos están pensados para usarse en ComfyUI junto con modelos base de MiniMax H3 (variantes FL2VA, ref2va, etc.).

El propósito de estos archivos es reducir drásticamente el tamaño de LoRAs ya existentes (de 1-2 GB a 10-101 MB) mediante truncamiento SVD de los pesos originales, guardados en BF16, manteniendo entre el 79,6% y el 99,7% de la actualización de pesos original según el archivo. No es un modelo entrenado desde cero ni un modelo de texto: es material experimental escasamente probado, con una única validación externa reportada para dos de los archivos rank 1.

Su relevancia es limitada y de nicho: sirve para quienes experimentan con MiniMax H3 en ComfyUI y quieren probar LoRAs de bajo rango para reducir uso de memoria y tiempo de carga, asumiendo que la mayoría de archivos no han sido renderizados ni validados visualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos base MiniMax H3 (no se especifica la arquitectura del modelo base) |
| Parametros totales | No disponible (son adaptadores LoRA, no un modelo completo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos guardados en BF16 tras truncamiento SVD) |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license-agreement (licencia comunitaria de MiniMax H3) |
| Formato de pesos | Adaptadores LoRA en BF16, compatibles con ComfyUI |

## Arquitectura y entrenamiento

Los archivos son adaptadores LoRA de bajo rango obtenidos mediante truncamiento SVD directo de los pesos de LoRAs originales, no mediante reentrenamiento. Los LoRAs de origen son: los turbo LoRAs de lightx2v (FL2V 4-step v1.3, FL2V 8-step v1.2, ref2v 8-step v1.1), el LoRA de 3 pasos TaoMate FL2VA de TaoLiveAIGC, los LoRAs full-critic de 4 y 8 pasos de DMAD (versiones ComfyUI) y el merge DARE de 4 LoRAs de silveroxides (FL2V Dareties 4to8step).

Los archivos `rank1_per_qkv` aplican rango 1 por separado a q, k y v dentro de la capa fusionada `qkv_proj`, mientras que los `rank4` usan un único rango 4 para toda la capa fusionada. El porcentaje de actualización de pesos conservado se mide como `1 - |W_original - W_small|^2 / |W_original|^2` sobre todas las capas LoRA (norma de Frobenius). Los archivos de DMAD conservan notablemente menos (87-91% en rank 4 per_qkv) porque su actualización se distribuye en más direcciones. Los archivos de 8-step v1.2 y Silver Dareties contienen capas `adaln_proj` que ComfyUI omite si la base está podada.

## Capacidades

- Adaptadores LoRA para generación de vídeo con audio sobre modelos base MiniMax H3.
- Compatibilidad con ComfyUI (los archivos DMAD son versiones ComfyUI).
- Reducción de tamaño de 1-2 GB a 10-101 MB por archivo.
- Los archivos `ref2v` requieren una base MiniMax H3 ref2va, no FL2VA.
- No es un modelo de texto: no tiene capacidades de generación de lenguaje, razonamiento, código ni tool calling.
- Soporte de multi-paso y ajuste de pasos de muestreo (4, 8 pasos según el archivo).

## Casos de uso

- Experimentación con MiniMax H3 en ComfyUI: probar LoRAs de bajo rango para reducir el uso de memoria y el tiempo de carga en entornos con VRAM limitada, sabiendo que la mayoría de archivos no han sido renderizados.
- Pruebas de generación de vídeo con audio a 864×480 y 4 pasos: el archivo `rank1_per_qkv` de 15 MB tiene una muestra renderizada con ajustes euler, simple, strength 1.0, video shift 6 y audio shift 3.
- Validación comparativa de calidad: el archivo rank 1 v1.3 se probó frente al LoRA completo a 1344×768, 124 frames y 8 pasos en cuatro prompts con una semilla, sin pérdida de calidad atribuible al rango 1.
- Integración en flujos de trabajo de ComfyUI con bases podadas: los archivos con `adaln_proj` se omiten automáticamente en esas capas y el resto sigue aplicándose.
- Exploración de merges DARE: el archivo Silver FL2V Dareties 4to8step permite probar un merge de 4 LoRAs reducido a rank 1 y rank 4.
- Investigación sobre truncamiento SVD de LoRAs: los datos de "weight update kept" permiten estudiar cuánta información sobrevive al truncamiento en distintos tipos de LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación reportada es cualitativa: los dos archivos rank 1 de v1.3 se renderizaron a 1344×768, 124 frames y 8 pasos frente al LoRA completo en cuatro prompts con una semilla, sin pérdida de calidad atribuible al rango 1; el archivo `per_qkv` fue habitualmente más cercano en audio. No se registraron tiempos de generación ni se hizo comprobación auditiva de las palabras habladas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base MiniMax H3, no del adaptador LoRA).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (formato de los archivos DMAD y TaoMate); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que no se registraron tiempos de generación.

## Comparativa con modelos similares

No disponible. No se proporcionan datos de modelos comparables en la información disponible. Como referencia interna, el propio repositorio compara cada archivo reducido con su LoRA original en términos de tamaño y porcentaje de actualización de pesos conservado (por ejemplo, FL2V 4-step v1.3 original de 1-2 GB frente a 10-15 MB en rank 1, con 95,7-97,5% de actualización conservada).

## Limitaciones y advertencias

- Material experimental: el autor indica que los archivos están "barely tested" y que solo dos archivos rank 1 de v1.3 fueron renderizados; el resto no ha sido renderizado.
- La métrica "weight update kept" describe los pesos, no cómo se ve el vídeo.
- Los archivos de DMAD conservan menos actualización (87-91%) y no se ha probado si eso afecta al vídeo.
- Los archivos de 8-step v1.2 y Silver Dareties contienen capas `adaln_proj` que ComfyUI omite si la base está podada, con un mensaje de registro por capa.
- Los LoRAs `ref2v` requieren una base MiniMax H3 ref2va, no FL2VA.
- La licencia comunitaria de MiniMax H3 excluye de su territorio a la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos: no concede derechos en esas regiones.
- Se aplican las restricciones de uso y la Acceptable Use Policy de la licencia comunitaria de MiniMax H3.
- El crédito del entrenamiento corresponde a lightx2v, TaoLiveAIGC, ZhengmingYu y silveroxides; estos archivos son modificaciones (truncamiento SVD) de sus pesos.
- No es un modelo de lenguaje: no debe evaluarse como tal ni usarse para tareas de texto, código o razonamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PotatoForge/minimax-h3-mini-loras-experiments
- LoRA base lightx2v: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- LoRA base TaoLiveAIGC: https://huggingface.co/TaoLiveAIGC/TaoMate-H3-FL2VA
- LoRA base DMAD: https://huggingface.co/ZhengmingYu/DMAD
- LoRA base silveroxides: https://huggingface.co/silveroxides/MiniMax-H3_tests
- Muestra de vídeo: samples/rank1_per_qkv_864x480_4step.mp4 (dentro del repositorio)
- Licencia: LICENSE (MiniMax H3 Community License Agreement, dentro del repositorio)
