# prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview

## Resumen

OpenSCAD-Code-Qwen3.5-Preview es un modelo denso de 9.653 millones de parámetros desarrollado por prithivMLmods, derivado por ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-9B. Su propósito es la generación de código OpenSCAD (`.scad`) a partir de descripciones en lenguaje natural, traduciendo instrucciones textuales, especificaciones dimensionales y requisitos estructurales en código fuente de modelado 3D paramétrico. El modelo se entrenó sobre aproximadamente 11.000 muestras del dataset prithivMLmods/OpenSCAD-Code-to-3D-50K-HF.

El modelo se publica como versión preview experimental, con un proceso de razonamiento acortado respecto al Qwen3.5-9B original para priorizar la velocidad de generación de código. Está pensado para prototipado rápido de piezas mecánicas, carcasas, soportes, llaveros y otros objetos paramétricos que puedan renderizarse en OpenSCAD.

Es relevante ahora porque cubre un nicho poco atendido: la traducción de lenguaje natural a CAD programático. Al estar construido sobre un modelo multimodal image-text-to-text, hereda la pila de transformers de Qwen 3.5 y se distribuye con licencia Apache 2.0, lo que facilita su evaluación e integración en flujos de diseño generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), pipeline image-text-to-text |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones de la comunidad no publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 19,3 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B parámetros que hereda la arquitectura Qwen3.5 del modelo base Qwen/Qwen3.5-9B, con soporte multimodal image-text-to-text y la etiqueta `mtp` (multi-token prediction) presente en los tags del repositorio. El ajuste se realizó mediante SFT sobre aproximadamente 11.000 muestras del dataset OpenSCAD-Code-to-3D-50K-HF, orientadas a pares instrucción-código `.scad`. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación destacable es la reducción del proceso de razonamiento respecto al Qwen3.5-9B original: el modelo incorpora un proceso de pensamiento más corto (etiquetas think abreviadas) para acelerar la emisión de código. El autor menciona además un adaptador LoRA asociado (strangeropshf/open_scad-train-lora) como artefacto relacionado del entrenamiento. No se especifican detalles sobre atención lineal, decodificación especulativa ni otras optimizaciones de inferencia más allá de la recomendación de usar flash_attention_2.

## Capacidades

- Generación de código OpenSCAD (`.scad`) a partir de lenguaje natural.
- Modelado 3D paramétrico con primitivas geométricas, transformaciones, dimensiones y operaciones booleanas.
- Generación de código para componentes mecánicos, carcasas, soportes, abrazaderas y llaveros.
- Interpretación de descripciones textuales, especificaciones dimensionales e instrucciones estructurales.
- Proceso de razonamiento acortado (etiquetas think) orientado a latencia baja en generación de código.
- Pipeline multimodal image-text-to-text heredado del modelo base (entrada de imagen y texto).
- Conversacional y compatible con plantillas de chat vía `apply_chat_template`.
- Compatibilidad con text-generation-inference y endpoints.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Prototipado rápido de piezas mecánicas: el modelo convierte descripciones como "soporte en L con dos agujeros de 4 mm y espesor de 3 mm" en código `.scad` editable, acelerando la primera iteración de diseño antes del refinamiento manual.
- Generación de carcasas y envolventes: a partir de dimensiones de placa y altura de componentes, el modelo produce código paramétrico con operaciones booleanas para cavidades y aberturas, adecuado para iterar sobre variantes.
- Diseño de llaveros y objetos personalizados: permite generar geometría con texto en relieve y agujeros de sujeción a partir de una instrucción en lenguaje natural, como el ejemplo de la model card.
- Automatización de flujos CAD: el código `.scad` generado puede integrarse en pipelines que rendericen STL de forma automática, útil para generar catálogos de variantes paramétricas.
- Evaluación de investigación en generación de código 3D: sirve como banco de pruebas para medir la capacidad de modelos de lenguaje en modelado programático y en la traducción de especificaciones a código CAD.
- Asistencia en educación y talleres de diseño paramétrico: el modelo puede producir ejemplos de código OpenSCAD a partir de descripciones de alumnos, que luego se inspeccionan y corrigen en clase.
- Exploración multimodal: al heredar el pipeline image-text-to-text, permite experimentar con instrucciones que combinen imagen de referencia y texto para guiar la generación de geometría, aunque esta capacidad no está validada específicamente para OpenSCAD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 9.653 millones de parámetros requieren aproximadamente 19,3 GB de pesos, por lo que se necesitan alrededor de 20-24 GB de VRAM contando caché KV y overhead.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; GPUs de 16 GB solo con cuantización de 8 bits o inferior.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 ajustado; en RTX 4080/4070 Ti Super (16 GB) requiere cuantización.
- Opciones de despliegue: transformers con accelerate y flash_attention_2, text-generation-inference (TGI), y endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSCAD-Code-Qwen3.5-Preview | 9,65B | no disponible | Texto a código OpenSCAD (SFT) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Modelo generalista multimodal | no disponible en la información | Hugging Face |
| Adaptador open_scad-train-lora | no disponible | no disponible | LoRA para OpenSCAD | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos especializados en generación de OpenSCAD en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo experimental en preview: el autor indica explícitamente que no debe considerarse listo para producción.
- Puede generar artefactos geométricos, estructuras malformadas o elementos de diseño no deseados.
- Puede producir sintaxis OpenSCAD inválida u operaciones no soportadas.
- Puede generar geometría incompleta, con componentes faltantes o dimensiones incorrectas.
- La calidad depende fuertemente de la claridad del prompt; instrucciones ambiguas degradan el resultado.
- Idioma limitado al inglés según la model card.
- No se documentan sesgos conocidos ni el número de tokens de entrenamiento, lo que dificulta evaluar la cobertura del dominio.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el estado experimental y la ausencia de garantías de corrección desaconsejan su uso directo en producción sin inspección y depuración manual del código generado.
- No se han publicado resultados de benchmarks que permitan estimar su fiabilidad frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/prithivMLmods/OpenSCAD-Code-to-3D-50K-HF
- Adaptador LoRA relacionado: https://huggingface.co/strangeropshf/open_scad-train-lora
