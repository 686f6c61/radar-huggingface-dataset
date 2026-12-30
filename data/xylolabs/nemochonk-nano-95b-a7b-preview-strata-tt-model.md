# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model es una version cuantizada y empaquetada para hardware Tenstorrent Blackhole del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo MoE de 95.000 millones de parametros totales con 7.000 millones activos. Lo publica Xylolabs como un proyecto comunitario independiente, no afiliado a Tenstorrent Inc., dentro del ecosistema de herramientas tt-model (tt-model-manager, tt-model-cache, tt-model-catalog).

El modelo resuelve un problema concreto: ejecutar localmente un MoE de 95B en un QuietBox 2 con dos tarjetas P300x2 (cuatro chips Blackhole, 128 GB de GDDR6) mediante tensor parallel TP4 y expert parallel EP4. Los expertos se almacenan en BFP8 (bfloat8_b) y el resto de pesos en BF16, alcanzando una divergencia KL media de 0.0018 frente al modelo nativo en MXFP4 sobre 3.060 tokens.

Es relevante ahora por su perfil de despliegue: 33,5 tokens/s de generacion en batch 1 con 4,99 J/tok y 167,3 W, y un almacen empaquetado de 96 GB (descarga de 59 GiB). Las limitaciones son explicitas: solo texto, un unico usuario (max_num_seqs: 1) y una ventana de contexto de 4.224 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), cuantizado para Tenstorrent Blackhole |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 4.224 tokens |
| Tipos de cuantizacion | Expertos en BFP8 (bfloat8_b); resto de pesos en BF16; modelo base nativo en MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (pesos); scripts Apache-2.0 |
| Formato de pesos | Almacen tt-model empaquetado (96 GB); descarga de 59 GiB |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95B con 7B de parametros activos por token, desarrollado por Mistral. Esta variante de Xylolabs es una conversión cuantizada (base_model_relation: quantized): traduce el modelo nativo MXFP4 a un formato ejecutable en los chips Tensix de Blackhole, con los expertos en BFP8 y el resto en BF16. El despliegue usa paralelismo tensorial TP4 y paralelismo de expertos EP4 sobre cuatro chips en anillo 1x4, con 24,95 GiB por chip.

No se dispone de detalles sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO, ya que la informacion proporcionada solo cubre la conversion y el despliegue. Como innovaciones tecnicas documentadas, destacan el formato BFP8 para expertos, el empaquetado en tt-model-cache y el soporte de vLLM como backend de servicio.

## Capacidades

- Generacion de texto unicamente (text only, segun la model card).
- Inferencia de un unico usuario por instancia (max_num_seqs: 1).
- Ventana de contexto de 4.224 tokens.
- Capacidad de razonamiento y codigo heredada del modelo base Mistral MoE, aunque no documentada en esta ficha.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio.
- No se documentan capacidades multilingues explicitas; los idiomas figuran como no disponibles.
- Servible via tt-model serve y compatible con vLLM como backend.

## Casos de uso

- Asistente local de un solo usuario en una QuietBox 2: el modelo sirve generacion de texto a 33,5 tok/s con un consumo de 167,3 W, adecuado para escritorios de desarrollo con hardware Tenstorrent.
- Generacion de codigo en un entorno de desarrollo interno: con 4.224 tokens de contexto y un solo usuario por instancia, es util para completar funciones o explicar ficheros pequenos en local sin depender de la nube.
- Prototipado de inferencia MoE en hardware no GPU: permite a investigadores validar arquitecturas MoE de 95B/7B en chips Blackhole antes de portar a produccion.
- Evaluacion comparativa de cuantizacion BFP8: la KL de 0.0018 frente al MXFP4 nativo lo convierte en una referencia practica para medir perdida de precision en conversion de pesos.
- Despliegue en entornos con restricciones energeticas: 4,99 J/tok lo hace apto para laboratorios o instalaciones donde el consumo por token importa mas que el throughput maximo.
- Servicio de texto para herramientas internas de una organizacion que ya disponga de tt-model-manager y quiera servir el modelo en el puerto 20000 con tt-model check para verificar salud.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT | Prefill | Generacion | Consumo | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p300x2 | 512 | 128 | 1 | 0,91 s | 561,2 tok/s | 33,5 tok/s | 167,3 W | 4,99 |

Notas de rendimiento: 33,5 tok/s hasta 2.048 tokens y 28,3 tok/s por encima; en una configuracion d4096 se obtienen 28,3 tok/s con 160,8 W. El QuietBox 2 consume 180 W por chip en batch 1. Precision de la conversion:

| Build | KL WikiText | KL held-out | KL chat | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs tt-model | 0,0021 | 0,0018 | 0,0014 | 0,0018 | 97,8% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Blackhole P300x2, configuracion 2x p300c en anillo 1x4 con 128 GB de GDDR6 (cuatro chips, 24,95 GiB por chip).
- Memoria: almacen empaquetado de 96 GB; descarga de 59 GiB; ambos se conservan salvo que se pase --store.
- Sistema: Linux x86_64, TT-KMD >= 2.11 y tt-model-manager (tt-model).
- Tiempo de arranque: la primera ejecucion compila los kernels; las posteriores tardan aproximadamente un minuto. El empaquetado inicial del almacen tarda unos 36 minutos.
- Despliegue: tt-model pull / serve / check / stop, con servicio en el puerto 20000 y soporte de vLLM como backend.
- No cabe en GPU de consumo: el despliegue documentado es exclusivo de Blackhole; no hay datos de VRAM para RTX 4090 ni similares.
- Latencia: TTFT de 0,91 s con ISL 512 y OSL 128; prefill de 561,2 tok/s; generacion de 33,5 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model | 95B MoE | 7B | 4.224 | 33,5 tok/s, 167,3 W, KL 0.0018 | Mistral 5 Ecosystem Open-Weight | Hugging Face (Xylolabs) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base nativo MXFP4) | 95B MoE | 7B | no disponible | No disponible en esta ficha | Mistral 5 Ecosystem Open-Weight | Hugging Face (Mistral) |
| Alternativas GPU de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo texto: no hay capacidades multimodales ni de audio documentadas.
- Un unico usuario simultaneo (max_num_seqs: 1), no apto para servicio multiusuario sin escalado horizontal.
- Contexto corto: 4.224 tokens frente a ventanas mucho mayores en modelos actuales; inadecuado para documentos largos.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue sin evaluacion previa.
- La licencia de pesos es la Mistral 5 Ecosystem Open-Weight License, con condiciones de uso comercial que deben revisarse antes de produccion; los scripts son Apache-2.0.
- Proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones.
- En produccion, el almacen de 96 GB y el empaquetado inicial de 36 minutos implican planificacion de disco y de tiempos de arranque.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Strata-tt-model
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nemochonk-nano-95b-a7b-preview-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: ./BENCHMARKS.md (en el repositorio del modelo)
