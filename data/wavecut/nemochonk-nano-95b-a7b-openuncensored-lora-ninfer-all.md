# WaveCut/NemoChonk-Nano-95B-A7B-OpenUncensored-LoRA-NInfer-all

## Resumen

NemoChonk-Nano-95B-A7B-OpenUncensored-LoRA-NInfer-all es un adaptador LoRA de 1,85 MB publicado por WaveCut que aplica una edicion de tipo abliteration sobre el modelo base WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all, identificado por el autor como una variante de Mistral 5 Nano (NemoChonk 95B-A7B Preview) con arquitectura MoE de 95.000 millones de parametros totales y 7.000 millones activos segun la nomenclatura del repositorio. El adaptador no contiene pesos base: es un fichero GGUF con columnas de base en FP32 y factores de fuerza que el motor NInfer-all resta de las salidas del modelo en tiempo de inferencia.

La relevancia practica del artefacto es de ingenieria de despliegue: permite activar y desactivar la edicion por peticion sin recargar el modelo, mediante el campo `lora` del cuerpo de la peticion o la cabecera de respuesta `X-NInfer-LoRA`. Segun la model card, la edicion v2 elimina tres direcciones con fuerza 1,15 en los bloques 8 a 35, cubriendo 28 mixers y las 22 salidas FFN de ese rango, incluida la rama enrutada, y esta dirigida exclusivamente a la variante Nano.

El modelo depende de un runtime concreto: NInfer-all 2026-12-21.6 o posterior, distribuido como binarios para Linux y Windows o como imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta). No es un adaptador portable a vLLM, llama.cpp u Ollama sin trabajo adicional. El repositorio tiene 145 descargas y 1 like en el momento de la consulta, y un tamano de 0,0 GB, coherente con un adaptador de 1,85 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre el modelo base Mistral 5 Nano / NemoChonk 95B-A7B Preview; el adaptador es un LoRA de edicion direccional (abliteration) |
| Parametros totales | 95B en el modelo base (segun nomenclatura del ID; no verificado) |
| Parametros activos | 7B en el modelo base (segun nomenclatura del ID; no verificado); el adaptador no anade parametros activos apreciables (1,85 MB) |
| Longitud de contexto | 65.536 tokens en el ejemplo de configuracion de la model card |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF (columnas de base FP32 y factores de fuerza); el modelo base de referencia usa MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en metadatos de Hugging Face) |
| Formato de pesos | GGUF para el adaptador LoRA; el base de referencia se distribuye como `.ninfer` (NemoChonk-Nano-95B-A7B-Preview-MXFP4-ninferall-v4.ninfer) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: la model card menciona 28 mixers y 22 salidas FFN en los bloques 8 a 35, con una rama enrutada de expertos que en el ejemplo de despliegue reside en memoria de host (unos 45 GiB). El adaptador no es un fine-tune con descenso de gradiente, sino una edicion direccional derivada del fichero `abliteration_edit.safetensors` de OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, convertido con la herramienta `openuncensored_lora.py` de NInfer-all.

El mecanismo matematico esta descrito en la model card: para cada columna de base `b` almacenada en FP32, NInfer-all resta `scale x strength x b x (b^T y)` sobre la salida `y` del escritor, usando el `y` original para todas las columnas. La edicion v2 aplica tres direcciones con fuerza 1,15 en los bloques 8 a 35 y afecta tanto a los mixers como a las salidas FFN, incluida la rama enrutada. El adaptador no se convierte al cambiar de cuantizacion o de fine-tune, pero el efecto puede variar entre ellos y el autor indica que no ha evaluado fine-tunes individuales. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset, RLHF, DPO ni proceso de alineamiento del modelo base.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Mistral 5 Nano (NemoChonk 95B-A7B Preview).
- Decodificacion especulativa por defecto en NInfer-all ("drafting") con un unico request simultaneo; segun la model card, el texto resultante es el mismo que el de decodificacion plana.
- Control fino de la edicion por peticion: omitir el campo `lora` aplica las fuerzas de origen, `"lora": []` desactiva todos los adaptadores externos y `"lora": [{"id": 0, "scale": 0.5}]` aplica la mitad de las fuerzas.
- Introspeccion mediante `GET /lora-adapters` y la cabecera HTTP `X-NInfer-LoRA`, que devuelve la lista activa de adaptadores y sus escalas, incluido en respuestas en streaming.
- Reduccion del comportamiento de rechazo ("uncensored") mediante la edicion direccional sobre 28 mixers y 22 salidas FFN de los bloques 8 a 35.
- Capacidades adicionales del base (codigo, matematicas, tool calling, agentes, vision, audio, multilingue) no estan documentadas en la informacion disponible.

## Casos de uso

- Despliegue de un modelo sin rechazos con interruptor por peticion: un unico GGUF sirve al modelo base con la edicion aplicada por defecto, y un cliente puede desactivarla con `"lora": []` cuando necesite una respuesta con las salvaguardas originales, sin recargar los pesos.
- Pruebas A/B de alineamiento en investigacion: con escalas como 0,5 o 1,0 se puede medir el efecto de la edicion sobre un mismo prompt y modelo, y registrar la escala efectiva mediante la cabecera `X-NInfer-LoRA`.
- Serving con contexto largo: el ejemplo de configuracion usa 65.536 tokens, adecuado para procesar documentos extensos o conversaciones multi-turno largas con un MoE de 7B activos.
- Orquestacion de agentes y generacion de codigo si el modelo base las soporta: al ser un adaptador sobre Mistral 5 Nano, las capacidades del base se conservan (no hay evidencia documentada en la model card sobre tool calling en este artefacto).
- Experimentos de interpretabilidad: las direcciones eliminadas (tres direcciones, fuerza 1,15, bloques 8 a 35) permiten estudiar que representaciones internas controlan el comportamiento de rechazo en un MoE de 95B.
- Prototipado en maquinas con VRAM limitada: al mantener los expertos enrutados en memoria de host (45 GiB), el despliegue necesita mas RAM de sistema que GPU dedicada, lo que permite servir el modelo en estaciones de trabajo con GPU consumer.
- Integracion en pipelines reproducibles con contenedores: la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` en Pascal/Volta) permite fijar la version del motor, requisito porque el adaptador exige NInfer-all 2026-12-21.6 o posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Software obligatorio: NInfer-all 2026-12-21.6 o superior; binarios para Linux y Windows o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (usar `cuda12.9` en GPU Pascal y Volta).
- Memoria de host: aproximadamente 45 GiB para los expertos enrutados, segun la configuracion de ejemplo de la model card.
- VRAM: no disponible de forma precisa; la model card no indica capacidad de GPU, solo que los expertos enrutados se mantienen en memoria de host.
- GPU recomendadas: no disponible; el rango de imagenes (CUDA 12.9 para Pascal/Volta y CUDA 13.4) indica soporte desde generaciones antiguas de NVIDIA hasta las actuales, pero no se concretan modelos.
- Cabe en GPU consumer: no confirmado; el requisito de 45 GiB en RAM de host sugiere que la viabilidad depende mas de la memoria de sistema que de la GPU.
- Opciones de despliegue: NInfer-all (`ninfer-serve --config`, opcion `--lora`), API HTTP con campo `lora` por peticion y `GET /lora-adapters`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. La model card indica decodificacion especulativa por defecto con un request a la vez y afirma que el texto es identico al de decodificacion plana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (OpenUncensored LoRA) | 1,85 MB (edita un MoE de 95B/7B activos) | 65.536 tokens en el ejemplo | Sin benchmarks publicados | mistral-5-ecosystem-open-weight-license | Hugging Face, requiere NInfer-all >= 2026-12-21.6 |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | No disponible (base 95B/7B activos) | No disponible | No disponible | No disponible | Hugging Face (origen del `abliteration_edit.safetensors`) |
| WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all | 95B / 7B activos (sin verificar) | 65.536 tokens en el ejemplo | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, formato `.ninfer`, requiere NInfer-all |

No se conocen alternativas comparables con datos verificables en la informacion disponible; las diferencias entre este adaptador y el modelo base se limitan a la aplicacion de la edicion direccional, no a parametros ni a contexto.

## Limitaciones y advertencias

- Dependencia fuerte del runtime: el adaptador solo funciona en NInfer-all 2026-12-21.6 o posterior; no es portable a otros motores de inferencia sin conversion.
- Efecto no uniforme: la model card advierte de que el efecto puede variar entre cuantizaciones y fine-tunes, y que los fine-tunes individuales no han sido evaluados.
- Riesgo de doble aplicacion: el autor recomienda partir de un modelo base sin edicion previa para no aplicar la edicion dos veces.
- Alcance limitado: la edicion v2 esta dirigida solo a la variante Nano; no se garantiza su comportamiento en otras variantes de la familia.
- Sin salvaguardas de rechazo: al eliminar direcciones de comportamiento, la probabilidad de generar contenido sensible aumenta; el campo `"lora": []` permite revertir la edicion por peticion, pero no restaura ninguna proteccion que no este en el modelo base.
- Riesgo de alucinacion del modelo base: no existe evaluacion publicada en este artefacto.
- Licencia: mistral-5-ecosystem-open-weight-license con condiciones especificas en `LICENSE.md`; el uso comercial esta sujeto a esos terminos y no se detallan en la informacion disponible.
- Idiomas: no disponible; no se documenta cobertura multilingue.
- Calidad del repositorio: 145 descargas y 1 like, tamano de repo de 0,0 GB y ausencia de benchmarks y de ejemplos de evaluacion; conviene validar el comportamiento en el caso de uso concreto antes de llevarlo a produccion.
- Concurrencia: la configuracion de ejemplo procesa un request cada vez; el rendimiento bajo carga concurrente no esta documentado.
- Mantenimiento: el autor depende de financiacion externa para alquilar GPU; el soporte del runtime puede no sostenerse a largo plazo.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-OpenUncensored-LoRA-NInfer-all
- Modelo base en Hugging Face: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all
- Origen de la edicion (OpenUncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored/blob/a9a8737274d631c15ac299a433ce5ef3253b661c/abliteration_edit.safetensors
- Repositorio de NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release minima requerida (2026-12-21.6): https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-21.6
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Script de conversion del adaptador: https://github.com/iamwavecut/ninfer-all/blob/master/tools/convert/openuncensored_lora.py
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (usar `cuda12.9` en Pascal y Volta)
- Contacto del autor para patrocinio: https://selit.ski/#contact
