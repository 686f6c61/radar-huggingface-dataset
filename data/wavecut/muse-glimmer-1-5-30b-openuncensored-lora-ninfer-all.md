# WaveCut/Muse-Glimmer-1.5-30B-OpenUncensored-LoRA-NInfer-all

## Resumen

Muse-Glimmer-1.5-30B-OpenUncensored-LoRA-NInfer-all es un adaptador LoRA en formato GGUF de 7,79 MB publicado por WaveCut. No es un modelo completo, sino un parche de "abliteration" (edicion de direcciones internas) que permite activar o desactivar el comportamiento sin censura de Muse Glimmer 1.5 30B por peticion, sin recargar el modelo base.

El adaptador se apoya en el motor de inferencia NInfer-all, que proyecta las salidas de las capas de atencion y MLP del modelo activo sobre 104 direcciones FP32 almacenadas en el GGUF. Es reutilizable entre fine-tunes compatibles de Muse Glimmer 1.5 30B (mismas dimensiones de capa y proyeccion, sin ablacion embebida), lo que evita reconvertir el adaptador para cada cuantizacion o fine-tune.

Su relevancia practica es la modularidad: el mismo fichero sirve para el modelo base NVFP4 o INT4, y el efecto se controla por peticion via el campo `lora` del cuerpo JSON, con escalas de 0 a 1, lo que permite comparar comportamiento censurado y sin censura en la misma instancia de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Muse Glimmer 1.5 30B (transformer; arquitectura exacta del base no disponible) |
| Parametros totales | No disponible (el adaptador pesa 7,79 MB; el modelo base tiene 30B segun su nombre) |
| Parametros activos | No disponible (no consta que el base sea MoE) |
| Longitud de contexto | 128K (configuracion de ejemplo suministrada con el adaptador) |
| Tipos de cuantizacion | El adaptador es GGUF; el base se distribuye en NVFP4 e INT4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA); modelo base en `.ninfer` |

## Arquitectura y entrenamiento

El fichero contiene un adaptador LoRA que preserva bit a bit las 104 direcciones FP32 originales del edit OpenUncensored y anade las matrices A del LoRA calculadas a partir de los pesos NVFP4 del modelo base. NInfer-all aplica esas direcciones a las salidas de atencion y MLP del modelo activo en tiempo de ejecucion, mediante proyeccion sobre las direcciones almacenadas.

El adaptador fue convertido por WaveCut con el conversor `muse_glimmer_lora.py` del repositorio NInfer-all a partir de `abliteration_edit.safetensors` publicado por OpenUncensored. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, ni si el base uso RLHF o DPO. El autor indica que el adaptador se ha probado sobre las versiones NVFP4 e INT4 del base, pero no sobre fine-tunes individuales.

## Capacidades

- Aplicacion y desactivacion por peticion del edit sin censura: campo `lora` ausente aplica el edit a fuerza completa; `"lora": []` usa el modelo base; `"lora": [{"id": 0, "scale": 0.5}]` aplica media proyeccion.
- Compatibilidad con multiples adaptadores simultaneos: una lista vacia desactiva todos para esa peticion; `GET /lora-adapters` lista IDs y escalas de arranque.
- Trazabilidad de adaptadores activos: cabecera HTTP `X-NInfer-LoRA` en builds de NInfer-all que la soportan, con `source` igual a `default` o `request`.
- Reutilizacion entre fine-tunes compatibles de Muse Glimmer 1.5 30B con las mismas dimensiones de capa y proyeccion y sin ablacion embebida.
- Vision y contexto de 128K segun la configuracion de ejemplo del autor (dependen del modelo base, no del adaptador).
- Generacion de texto, razonamiento, codigo y tool calling: heredados del modelo base; el adaptador no anade ni retira capacidades funcionales, solo modifica el comportamiento de rechazo.

## Casos de uso

- Evaluacion comparativa de censura: lanzar la misma peticion con `"lora": []` y con el edit activo a escala 1.0 para medir diferencias de respuesta en un unico servidor, sin reiniciar el proceso.
- Investigacion de seguridad y alineamiento: estudiar el efecto de la ablacion sobre las direcciones de rechazo variando la escala (0.25, 0.5, 0.75, 1.0) y observando la degradacion de utilidad.
- Despliegue con control por usuario: activar el edit solo para peticiones de determinados clientes mediante el campo `lora` del cuerpo JSON, manteniendo el comportamiento por defecto para el resto.
- Servidores multi-tenant sobre un mismo base: cargar varios adaptadores y desactivarlos selectivamente con `"lora": []` para aislar peticiones que requieren el modelo sin editar.
- Auditoria de inferencia: usar la cabecera `X-NInfer-LoRA` para registrar que adaptador y escala se aplicaron a cada peticion en logs de produccion.
- Reutilizacion en fine-tunes: aplicar el mismo GGUF a fine-tunes compatibles de Muse Glimmer 1.5 30B sin reconvertir el adaptador por cada cuantizacion.
- Experimentos de cuantizacion: comparar el efecto del edit sobre NVFP4 e INT4 con el mismo fichero, ya que el autor lo probo en ambas versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 7,79 MB; el requisito real lo marca el modelo base. El autor indica que la configuracion de ejemplo usa contexto de 128K con vision en una GPU de 24 GB.
- GPU recomendadas: no disponible de forma explicita; 24 GB es el minimo indicado por el autor para la configuracion de ejemplo (clase RTX 4090 / RTX 3090 / A5000).
- Cabe en GPU consumer de 24 GB con el base en NVFP4 o INT4; no se garantiza en GPUs de menos VRAM.
- Opciones de despliegue: `ninfer-serve` con `--config` o `--lora`; el adaptador solo se ha probado en NInfer-all, otros motores no han sido testeados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OpenUncensored-LoRA-NInfer-all | Adaptador 7,79 MB sobre base 30B | 128K (config. ejemplo) | Apache-2.0 | GGUF (LoRA) | Control por peticion, reutilizable entre fine-tunes |
| Muse-Glimmer-1.5-30B-NVFP4-NInfer-all | 30B | 128K (config. ejemplo) | Apache-2.0 | `.ninfer` | Modelo base sin el edit |
| Muse-Glimmer-1.5-30B-Uncensored (OpenUncensored) | 30B | No disponible | No disponible | safetensors | Modelo completo con el edit embebido; rechaza adaptador externo |
| Otros adaptadores abliteration en GGUF | Variable | Depende del base | Variable | GGUF | Requieren reconversion por fine-tune; este no |

## Limitaciones y advertencias

- El adaptador solo se ha probado en NInfer-all; otros motores de inferencia no han sido testeados.
- El efecto puede variar segun el fine-tune; los fine-tunes individuales no han sido evaluados por el autor.
- El adaptador no funciona con el modelo completo Uncensored, que ya contiene el edit y rechaza un adaptador externo.
- Otras familias de modelos necesitan sus propias direcciones; este GGUF no es portable fuera de Muse Glimmer 1.5 30B.
- Al eliminar el comportamiento de rechazo aumenta el riesgo de generar contenido danino o inapropiado; el autor remite a la politica de uso de Muse Glimmer.
- Licencia Apache-2.0 en el adaptador, pero el uso del modelo base y del edit puede estar sujeto a la politica de uso del autor original; revisar `USAGE_POLICY.md`.
- No hay datos de sesgos, alucinacion, idiomas ni benchmarks disponibles.
- El recuento de parametros no esta verificado y el tamano del repo es 0,0 GB; no inferir VRAM a partir de esos datos.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OpenUncensored-LoRA-NInfer-all
- Modelo base NVFP4: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all
- Edit original OpenUncensored: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored/blob/main/abliteration_edit.safetensors
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Conversor LoRA: https://github.com/iamwavecut/ninfer-all/blob/master/tools/convert/muse_glimmer_lora.py
- Guia de adaptadores: https://iamwavecut.github.io/ninfer-all/docs/adapters.html#lora-adapters-on-muse-glimmer
- PR de cabecera `X-NInfer-LoRA`: https://github.com/iamwavecut/ninfer-all/pull/1180
- Licencia: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OpenUncensored-LoRA-NInfer-all/blob/main/LICENSE
- Politica de uso: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OpenUncensored-LoRA-NInfer-all/blob/main/USAGE_POLICY.md
