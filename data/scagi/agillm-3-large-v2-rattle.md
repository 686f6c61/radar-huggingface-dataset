# ScAGI/AGILLM-3-large-v2-Rattle

## Resumen

AGILLM-3-large-v2-Rattle es un paquete de inferencia en CPU para el modelo AGILLM-3-large-v2 (variante SFT v21) publicado por OpenTransformer bajo licencia Apache-2.0. El repositorio ScAGI/AGILLM-3-large-v2-Rattle no contiene un modelo nuevo entrenado: redistribuye el checkpoint upstream fijado a un commit concreto y aporta el codigo fuente de una implementacion autoregresiva de 24 capas que se ejecuta en CPU mediante mmap de solo lectura y bucles de proyeccion nativos ("Rattle") con tiling.

El objetivo del proyecto es ofrecer una via de ejecucion reproducible y verificable en x86-64 Linux sin GPU, con un exportador que convierte el checkpoint original (`final.pt`) a un archivo safetensors seleccionando los 317 roles autoregresivos. La implementacion no es un drop-in de Transformers, ni incluye tokenizador, ni motor GPU, ni backend de entrenamiento; se limita a la inferencia autoregresiva y a la verificacion de paridad numerica frente a una fixture concreta.

Su relevancia es acotada pero tecnica: sirve como referencia de ejecucion determinista en CPU (paridad bit a bit de logits escalares frente a la ruta con tiling, preservacion de IDs greedy y EOS) y como ejemplo de empaquetado reproducible con verificacion de checksum SHA-256 del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo, 24 capas (segun la implementacion Rattle incluida) |
| Parametros totales | no disponible (el exportador maneja 317 roles AR; el tamano exacto en parametros no se indica) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el exportador genera safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (exportado desde `final.pt` original) |

## Arquitectura y entrenamiento

El modelo base, AGILLM-3-large-v2 (release SFT v21 de OpenTransformer), no se describe en detalle en la informacion disponible: no se especifican numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. La unica informacion arquitectonica proviene de la implementacion companion: 24 capas, ejecucion autoregresiva en CPU, con proyecciones nativas "Rattle" y tiling de bloques.

El componente tecnico destacable de este repositorio es el pipeline de exportacion e inferencia: el exportador usa `torch.load(weights_only=True, mmap=True)` sin fallback a pickle, selecciona los 317 roles AR y escribe en chunks acotados, requiriendo aproximadamente 2,27 GB de espacio libre adicional al checkpoint fuente. La implementacion Rattle usa mmap de solo lectura y un pequeno shim en C que aporta contadores de mapeo y recursos, no matematicas del modelo. El checkpoint original esperado tiene SHA-256 `e359a0ba5b0df8db0696316a52e29951babe519a6eee157dfd1bc2b85bd7c605`, y la libreria Rattle debe obtenerse en la revision `3237c1496bb7566637d2bacf51c67d8c984d4e56`.

## Capacidades

- Generacion de texto autoregresiva en CPU (24 capas, inferencia greedy verificada).
- Ejecucion determinista con paridad bit a bit de logits escalares frente a la ruta con tiling en la fixture del modelo real.
- Preservacion de IDs greedy y token EOS en la comparacion de referencia.
- Exportacion reproducible del checkpoint original a safetensors con verificacion de checksum.
- No incluye tokenizador: el punto de entrada no tokeniza texto de usuario.
- No es un drop-in de Transformers ni un motor GPU.
- No dispone de backend de entrenamiento.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Verificacion de integridad de checkpoints: el exportador permite convertir `final.pt` a safetensors solo si el SHA-256 coincide con el esperado, util en pipelines de auditoria de artefactos de modelos.
- Inferencia CPU en entornos sin GPU: la implementacion Rattle ejecuta el modelo en x86-64 Linux con mmap de solo lectura, adecuada para servidores sin acelerador o entornos air-gapped.
- Reproducibilidad de resultados: la fixture `prompt-ids.json` y `expected-ids.json` permite comprobar que una exportacion nueva produce los mismos IDs greedy y EOS, util para validar builds.
- Investigacion sobre motores de inferencia nativos: el codigo de tiling y proyecciones Rattle sirve como base para estudiar optimizaciones de memoria en CPU.
- Benchmarking de memoria y disco: los documentos `prefill-benchmark.md` y `native-benchmark.md` recogen mediciones emparejadas, observaciones de RAM y disco, utiles para dimensionar despliegues.
- Integracion en pipelines de CI: el script de build y la comparacion `mapped-ar wide-compare` pueden ejecutarse como test de regresion numerica tras cambios en el motor.
- Prototipado de inferencia de bajo nivel: al no depender de Transformers, es adecuado para entornos con restricciones de dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona mediciones emparejadas en `rattle/prefill-benchmark.md` y `rattle/native-benchmark.md` (RAM, disco, alcance de la prueba AnTT y limites explicitos), pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM: no aplica; la implementacion incluida es de CPU.
- Espacio en disco: aproximadamente 2,27 GB libres adicionales al checkpoint fuente durante la exportacion.
- CPU: x86-64 Linux con toolchain C; la ejecucion usa mmap de solo lectura y bucles de proyeccion nativos.
- GPU: no soportada por la implementacion Rattle incluida (no es un motor GPU).
- Despliegue: compilacion nativa con `build.sh`, `compile_ir.sh` y `link.sh`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; se remite a los documentos de benchmark del repositorio.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo nuevo: es un paquete de inferencia sobre el checkpoint de OpenTransformer/AGILLM-3-large-v2; los creditos del modelo fuente son de OpenTransformer bajo Apache-2.0.
- No incluye tokenizador, por lo que no puede procesar texto de usuario directamente con el punto de entrada documentado.
- No es un drop-in de Transformers ni un motor GPU; no sirve para despliegues acelerados.
- No incluye backend de entrenamiento ni ajuste fino.
- El exportador solo ha pasado una prueba sintetica de mapeo de roles; se recomienda validar con la comprobacion de paridad real tras cada exportacion.
- El orden de las cabeceras puede diferir del archivo usado en el benchmark, lo que puede afectar a comparaciones directas.
- Los logits de referencia independientes en PyTorch no estan empaquetados.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion y aviso correspondientes; no se documentan restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/AGILLM-3-large-v2-Rattle
- Checkpoint upstream y metadatos: https://huggingface.co/OpenTransformer/AGILLM-3-large-v2/tree/10109a67fd367e06374a6becb02047ba230478f9/sat_chat_polish_v21_20260522
- Modelo base: https://huggingface.co/OpenTransformer/AGILLM-3-large-v2
