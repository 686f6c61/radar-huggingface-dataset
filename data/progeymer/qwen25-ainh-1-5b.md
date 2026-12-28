# Progeymer/qwen25-ainh-1.5b

## Resumen
`qwen25-ainh-1.5b` es un adaptador LoRA publicado por el usuario Progeymer sobre el modelo base `unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`, una version cuantizada en 4 bits de Qwen2.5-1.5B-Instruct de Alibaba. El repositorio, de 0,3 GB, contiene unicamente los pesos del adaptador (formato PEFT), no el modelo completo, por lo que su uso requiere cargar el modelo base en 4 bits y superponer el adaptador.

El entrenamiento se ha realizado con SFT sobre LoRA, segun indican las etiquetas del repositorio (lora, sft, transformers, trl, unsloth), lo que sugiere un ajuste supervisado de bajo rango ejecutado probablemente con Unsloth y TRL. No obstante, la model card es una plantilla sin cumplimentar: no documenta datos de entrenamiento, hiperparametros, licencia, idiomas ni resultados de evaluacion.

Su relevancia es limitada y practica: se trata de un checkpoint comunitario experimental, con cero descargas y cero likes en el momento de la consulta, sin model card sustantiva ni evaluacion publicada. Resulta util unicamente como ejemplo de flujo de trabajo de ajuste fino LoRA sobre Qwen2.5-1.5B o para experimentacion local en GPU de consumo, siempre que se asuma la ausencia total de garantias de calidad, licencia y trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B-Instruct) con adaptador LoRA/PEFT superpuesto |
| Parametros totales | 1.500 millones en el modelo base (segundo la convencion de Qwen2.5-1.5B); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del repositorio; el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens segun la documentacion oficial de Qwen2.5 |
| Tipos de cuantizacion | Modelo base en BNB 4 bits (`unsloth-bnb-4bit`); cuantizaciones adicionales del adaptador no disponibles |
| Idiomas soportados | No disponible en la model card; el modelo base Qwen2.5 cubre ingles, chino y otros idiomas segun la documentacion oficial |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), libreria `peft` 0.22.0 |

## Arquitectura y entrenamiento
El repositorio contiene unicamente un adaptador LoRA (PEFT) entrenado mediante SFT sobre `unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`. Las etiquetas del repositorio confirman el uso de `peft`, `lora`, `sft`, `transformers`, `trl` y `unsloth`; la libreria declarada es PEFT 0.22.0 y el pipeline, `text-generation`. El modelo base es un transformer decoder-only de 1.500 millones de parametros, ajustado para instrucciones en su version Instruct, del que aqui solo se heredan las caracteristicas del adaptador.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion, si hubo RLHF o DPO, ni sobre hiperparametros como rango LoRA, alpha, tasa de aprendizaje, resolucion de datos o precision de entrenamiento. Tampoco se documenta ninguna innovacion tecnica (decodificacion especulativa, atencion lineal, hibridacion SSM u otras). La model card se ha dejado como plantilla con marcadores `[More Information Needed]` en todas las secciones.

## Capacidades
- Generacion de texto en modo conversacional segun el pipeline declarado (`text-generation`, `conversational`).
- Ajuste para instrucciones heredado del modelo base Qwen2.5-1.5B-Instruct.
- Capacidad de razonamiento, codigo y matematicas: no disponible en la informacion proporcionada (depende del modelo base, no documentado en esta ficha).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Capacidades especiales (vision, audio, modo de razonamiento con etiquetas think): no disponible.

## Casos de uso
- Experimentacion con LoRA en local: usar el adaptador sobre Qwen2.5-1.5B-Instruct para validar un pipeline de inferencia PEFT con 4 bits en una GPU de consumo (por ejemplo, RTX 3060 de 12 GB), aprovechando el reducido tamano del adaptador (0,3 GB).
- Fine-tuning continuado: partir de este adaptador como ejemplo real de SFT con Unsloth y TRL para replicar el flujo en otros dominios.
- Investigacion comparativa de tecnicas de ajuste base: servir de punto de partida para medir el impacto de LoRA de bajo rango frente al modelo base sin adaptador en carga de modelo y VRAM.
- Docencia y formacion tecnica: usar el repositorio como caso practico de como se estructura un checkpoint PEFT (configuracion de adaptador, safetensors, referencias al modelo base) en un curso de IA open source.
- Prototipado rapido de asistentes conversacionales: para demos internas de bajo coste, siempre que se asuma la ausencia de evaluacion y licencia clara.
- Evaluacion de riesgos en produccion: sirve como ejemplo de que un repositorio con model card vacia y sin licencia no debe integrarse en pipelines de produccion; util para auditoria tecnica y politicas internas de adopcion de modelos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador ocupa 0,3 GB; con el modelo base en BNB 4 bits el conjunto se situa aproximadamente en el rango de 1 a 3 GB de VRAM dependiendo del runtime y de la longitud de contexto (cifra estimada, no publicada).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en 4 bits; RTX 3060, RTX 4070, RTX 4090, A100 y H100 son compatibles por tamano, aunque su rendimiento real no esta documentado.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderno con 4 GB o mas y en Apple Silicon con memoria unificada, cargando el modelo base en 4 bits y superponiendo el adaptador PEFT.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y transformers con PEFT; la compatibilidad exacta con cada runtime no esta documentada y depende de la exportacion del adaptador al formato GGUF o de la fusion con el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Progeymer/qwen25-ainh-1.5b | 1.500 M (base) + LoRA | No disponible (base: hasta 32.768 tokens) | No disponible | HF, 0 descargas | Adaptador comunitario sin model card sustantiva |
| Qwen2.5-1.5B-Instruct (base) | 1.500 M | Hasta 32.768 tokens | Apache 2.0 segun documentacion oficial de Qwen | HF | Modelo oficial con fichas y benchmarks publicados |
| Qwen2.5-1.5B-Instruct con otros adaptadores LoRA | 1.500 M + LoRA | Depende del adaptador | Variable segun autor | HF | Numerosos adaptadores comunitarios, calidad y trazabilidad variables |
| Modelos de 1 a 3 B mas recientes (familia Qwen3, Llama 3.2 1B) | 1.000 a 3.000 M | Variable | Variable | HF | Alternativas con igualdad de categoria; versiones mas recientes con mejor rendimiento documentado |

## Limitaciones y advertencias
- Model card sin cumplimentar: faltan licencia, idiomas, datos de entrenamiento, hiperparametros, evaluacion y usos.
- Licencia no disponible: no se puede asumir uso comercial; con seguridad el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que condiciona el uso del adaptador.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados.
- Sin benchmarks: no se puede estimar calidad ni comparar con el modelo base.
- Dependencia del modelo base: el adaptador requiere cargar `unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`; cualquier incompatibilidad de versiones de `peft` o `transformers` puede impedir su carga.
- Sin trazabilidad de calidad: cero descargas y cero likes; no se recomienda su uso en produccion sin evaluacion propia.
- Limitaciones de contexto y de idioma: no disponibles; dependen del modelo base y no se han verificado en este adaptador.
- Caveat de produccion: el tamano (1,5 B) limita el rendimiento en tareas complejas de razonamiento, codigo y matematicas en comparacion con modelos mas grandes.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Progeymer/qwen25-ainh-1.5b
- Modelo base (4 bits): https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Referencia citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de huella de carbono (enlazada en la model card): https://mlco2.github.io/impact
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
