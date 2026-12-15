# Transovi/MiniMax-H3-GGUF-Q4_K-slim

## Resumen

`Transovi/MiniMax-H3-GGUF-Q4_K-slim` es una cuantización GGUF parcial (subset "slim") del modelo base `MiniMaxAI/MiniMax-H3`, publicada por el usuario Transovi. No se trata de un modelo entrenado desde cero, sino de un recorte de pesos ya cuantizados por terceros (unsloth y Comfy-Org) pensado para un caso de uso muy concreto: servir el modelo en un endpoint serverless de RunPod con caché de modelo.

El repositorio contiene únicamente el transformer `FL2VA` en cuantización Q4_K, el codificador de texto en Q4_K_M, un VAE de vídeo en fp16 y un VAE de audio en fp32. El total de parámetros registrados en los metadatos del Hub es de 20.111.438.744 (aproximadamente 20,1 mil millones), y el tamaño del repositorio es de 35,5 GB. La nomenclatura de los componentes (VAE de vídeo y VAE de audio, transformer `FL2VA`) indica que el modelo base es multimodal con generación de vídeo y audio, aunque la model card no detalla la arquitectura completa.

La relevancia de esta ficha es limitada pero real: documenta una cuantización de bajo perfil (0 descargas, 0 likes en el momento de la consulta) que ilustra cómo se distribuyen pesos GGUF parciales para despliegues serverless. La licencia es la MiniMax H3 Community License, con restricciones territoriales importantes que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el repositorio incluye un transformer denominado `FL2VA`, un codificador de texto, un VAE de vídeo y un VAE de audio |
| Parametros totales | 20.111.438.744 (según metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K (transformer), Q4_K_M (codificador de texto), fp16 (VAE de vídeo), fp32 (VAE de audio) |
| Idiomas soportados | No disponible |
| Licencia | MiniMax H3 Community License Agreement (`minimax-h3-community-license-agreement`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `MiniMaxAI/MiniMax-H3` en la documentación proporcionada. Los nombres de los componentes incluidos en el repositorio (`FL2VA` para el transformer, más un codificador de texto y dos VAE, uno de vídeo en fp16 y otro de audio en fp32) sugieren un modelo multimodal capaz de generar vídeo y audio a partir de texto, pero no hay confirmación explícita en la model card.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card de esta cuantización es meramente descriptiva del empaquetado: indica que los pesos provienen de `unsloth/MiniMax-H3-GGUF@babc040e` (transformer Q4_K y codificador de texto Q4_K_M) y de `Comfy-Org/MiniMax-H3@4b53a351` (VAE de vídeo fp16 y VAE de audio fp32), copiados sin modificar en el lado del servidor. No se describe ninguna innovación técnica propia de esta publicación.

## Capacidades

- Generación multimodal: la presencia de VAE de vídeo y de audio apunta a síntesis de vídeo y audio, aunque no se detallan las capacidades exactas.
- Procesamiento de texto: incluye un codificador de texto cuantizado en Q4_K_M, presumiblemente para condicionamiento por prompt.
- No hay información sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No hay información sobre capacidades multilingües ni sobre idiomas soportados.
- No se menciona modo de razonamiento (etiquetas think) ni otras capacidades especiales.

## Casos de uso

- Servicio serverless en RunPod: el repositorio está empaquetado explícitamente como "slim subset for a RunPod serverless cached model", de modo que su uso principal es cargar el transformer Q4_K y el codificador de texto Q4_K_M en un endpoint con caché, reduciendo el tiempo de arranque en frío al no incluir pesos redundantes.
- Generación de vídeo condicionada por texto: el transformer `FL2VA` junto con el VAE de vídeo en fp16 permitiría, en principio, producir clips de vídeo a partir de prompts textuales, siempre que el pipeline completo esté implementado en el servidor.
- Generación de audio o vídeo con pista sonora: el VAE de audio en fp32 sugiere la posibilidad de sintetizar audio asociado a la salida de vídeo, aunque no se documenta el pipeline exacto.
- Despliegue con memoria limitada: al usar cuantización Q4_K para el transformer y Q4_K_M para el codificador de texto, el conjunto cabe en GPUs de gama alta con menos VRAM que la versión fp16 del modelo base, lo que facilita servir el modelo en instancias con 24-48 GB.
- Prototipado e integración en ComfyUI: los pesos provienen de `Comfy-Org/MiniMax-H3`, por lo que el flujo natural es integrarlos en un grafo de ComfyUI para experimentación con generación multimodal.
- Evaluación comparativa de cuantizaciones: al ser un subset documentado con hashes de commit concretos, sirve como referencia reproducible para medir la degradación de calidad de Q4_K frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el repositorio ocupa 35,5 GB en disco y el transformer Q4_K más el codificador de texto Q4_K_M dominan ese tamaño; se necesitaría VRAM adicional para los VAE (vídeo fp16 y audio fp32) y para los buffers de activación.
- GPU recomendadas: no disponibles en la documentación. Por el tamaño del conjunto, cabría esperar GPUs de 40-80 GB (A100, H100) para cargar todo el pipeline con holgura, aunque no hay confirmación.
- ¿Cabe en GPU de consumo? No hay datos. Con 35,5 GB de pesos en disco, una RTX 4090 de 24 GB no podría cargar el conjunto completo en VRAM sin offloading.
- Opciones de despliegue: el repositorio está pensado para RunPod serverless con caché de modelo. Al estar en formato GGUF, es compatible en principio con llama.cpp y otros runners GGUF, pero no se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (multimodal vídeo/audio de ~20B) ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Restricción territorial de la licencia: la MiniMax H3 Community License excluye expresamente de su "Applicable Territory" la Unión Europea, el Reino Unido, la República de Corea y los Estados Unidos. El uso del modelo en esos territorios requiere revisar los términos de la licencia en el enlace oficial.
- No es un producto oficial de MiniMax: la model card lo declara explícitamente ("Not an official MiniMax product"), por lo que no hay soporte ni garantías del fabricante.
- Subset parcial: solo incluye el transformer Q4_K, el codificador de texto Q4_K_M y los VAE; no es un paquete completo y puede requerir componentes adicionales del modelo base para funcionar.
- Cuantización agresiva: Q4_K y Q4_K_M introducen pérdida de calidad frente a fp16/bf16; no hay evaluación publicada del impacto en la salida.
- Sin datos de sesgos, alucinación ni idiomas: la model card no documenta sesgos conocidos, tasas de alucinación ni cobertura lingüística.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- Fecha de creación inusual: los metadatos indican 2026-12-15, lo que conviene verificar antes de confiar en el repositorio.
- Uso comercial: sujeto a la licencia comunitaria de MiniMax; no se garantiza uso comercial irrestricto.

## Enlaces

- Hugging Face: https://huggingface.co/Transovi/MiniMax-H3-GGUF-Q4_K-slim
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Origen de los pesos cuantizados: https://huggingface.co/unsloth/MiniMax-H3-GGUF (commit `babc040e`)
- Origen de los VAE: https://huggingface.co/Comfy-Org/MiniMax-H3 (commit `4b53a351`)
