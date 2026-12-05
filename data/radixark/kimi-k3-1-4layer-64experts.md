# RadixArk/Kimi-K3.1-4layer-64experts

## Resumen

Kimi-K3.1-4layer-64experts es un recorte parcial del modelo Kimi-K3.1-Pro desarrollado por Moonshot AI, publicado por el usuario RadixArk en Hugging Face. No se trata de un modelo de lenguaje funcional: es una porcion de 4 capas de un modelo base de 93 capas, disenada especificamente para probar pipelines de entrenamiento y de servicio (serving) en un solo nodo de 8 GPU. El autor advierte explicitamente de que sus generaciones carecen de sentido.

El recorte conserva las capas 0 a 3 del decodificador e incluye los tres tipos de bloque presentes en la arquitectura original: KDA con MLP denso (capa 0), KDA con MoE (capas 1 y 2) y MLA con indice DSA (lightning indexer) mas MoE (capa 3). Ademas, conserva los 64 primeros expertos enrutados de cada capa MoE, junto con los pesos del router y el sesgo de correccion de puntuaciones recortados a ese tamano.

Su relevancia es practica y acotada: permite validar infraestructura, kernels, formatos de cuantizacion y flujos de despliegue con la arquitectura real de Kimi-K3.1 sin necesidad de cargar el modelo completo. El repositorio ocupa 14,7 GB y contiene 11.987.559.104 parametros en formato safetensors de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas hibridas: KDA (capa 0 con MLP denso, capas 1-2 con MoE) y MLA con DSA lightning indexer y MoE (capa 3) |
| Parametros totales | 11.987.559.104 (recorte parcial, no el modelo completo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (config del modelo base sin cambios, valor no especificado en la informacion) |
| Tipos de cuantizacion | 8 bits; empaquetado MXFP4 para expertos, resto de dtypes copiados byte a byte |
| Idiomas soportados | no disponible |
| Licencia | kimi-k31-pro-license (licencia del modelo base Kimi-K3.1-Pro) |
| Formato de pesos | safetensors (6 shards, ~13,65 GiB) |

## Arquitectura y entrenamiento

El modelo es un recorte estructural de Kimi-K3.1-Pro, que consta de 93 capas en su version completa. La porcion publicada incluye unicamente las capas 0 a 3, elegidas para cubrir los tres tipos de bloque de la arquitectura: una capa inicial con atencion KDA y MLP denso, dos capas con KDA y mezcla de expertos, y una capa final con atencion MLA, indice DSA (lightning indexer) y MoE. El campo `text_config.num_hidden_layers` se ha ajustado a 4 y `text_config.num_experts` a 64; el resto de campos de configuracion permanecen identicos al modelo base.

Los tensores no pertenecientes al decodificador se conservan integros: embeddings, normalizacion final, LM head, pesos de salida AttnRes, torre de vision y proyector. El tokenizer, el processor y las configuraciones de generacion se copian sin cambios del modelo base. Los pesos proceden de la revision `80aff651e9b2d2f5b9f70f92a0a7a77054418e16` de `moonshotai/Kimi-K3.1-Pro`. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion disponible; al ser un recorte, no se ha realizado entrenamiento adicional.

## Capacidades

- No es un modelo de lenguaje utilizable: el autor indica que sus generaciones carecen de sentido.
- Sirve como banco de pruebas para pipelines de entrenamiento y serving sobre la arquitectura de Kimi-K3.1.
- Permite validar la carga de los tres tipos de bloque (KDA denso, KDA+MoE, MLA+DSA+MoE) en un unico nodo de 8 GPU.
- Conserva el tokenizer, el processor y las configuraciones de generacion del modelo base, lo que facilita probar flujos de preprocesado.
- Incluye la torre de vision y el proyector completos, lo que permite probar el pipeline multimodal aunque el decodificador sea parcial.
- Soporte de tool calling, agentes, razonamiento multilingue o modo thinking: no disponible (no aplica a un recorte no funcional).

## Casos de uso

- Pruebas de carga y despliegue: validar que un framework de serving (por ejemplo, vLLM o TGI con soporte de codigo personalizado) carga correctamente los tres tipos de bloque en un nodo de 8 GPU antes de pasar al modelo completo.
- Desarrollo de kernels: probar implementaciones de atencion KDA, MLA con indice DSA y enrutamiento MoE con 64 expertos sobre pesos reales de Kimi-K3.1.
- Validacion de pipelines de entrenamiento: comprobar el flujo de datos, el empaquetado MXFP4 y la integridad de los shards safetensors en un entorno de un solo nodo.
- Pruebas de cuantizacion: verificar conversiones a 8 bits y el manejo del empaquetado MXFP4 de los expertos sin necesidad de descargar el modelo completo.
- Integracion continua: usar el recorte como fixture en tests automatizados que comprueben compatibilidad de versiones de transformers, kernels y configuraciones.
- Pruebas del pipeline multimodal: ejercitar la torre de vision y el proyector completos con el decodificador parcial para validar el preprocesado de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no es utilizable para generacion, por lo que no procede evaluacion de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 14,7 GB y los pesos ~13,65 GiB en 8 bits; la carga completa requiere al menos 16 GB de VRAM, mas overhead de activaciones y del runtime.
- GPU recomendadas: el autor disena el recorte para un solo nodo de 8 GPU; tambien cabe en una GPU unica con 24 GB o mas (por ejemplo, RTX 4090 o A10G) para pruebas basicas de carga.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas de VRAM, aunque el rendimiento no es representativo del modelo completo.
- Opciones de despliegue: requiere frameworks con soporte de codigo personalizado (`custom_code`) y de la arquitectura kimi_k31; no se especifican frameworks concretos en la informacion disponible.
- Latencia y throughput: no disponible; al ser un recorte de 4 capas, las cifras no serian representativas del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| RadixArk/Kimi-K3.1-4layer-64experts | 11.987.559.104 (recorte de 4 capas) | no disponible | kimi-k31-pro-license | Pruebas de infraestructura |
| moonshotai/Kimi-K3.1-Pro | no disponible (93 capas) | no disponible | kimi-k31-pro-license | Modelo de lenguaje completo |
| Otros recortes parciales de modelos abiertos | variable | variable | segun modelo base | Pruebas de pipelines |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a proposito y estructura.

## Limitaciones y advertencias

- No es un modelo funcional: las generaciones son carentes de sentido, segun el propio autor.
- Solo contiene 4 de las 93 capas y 64 expertos enrutados por capa MoE; no representa el comportamiento del modelo base.
- No debe usarse en produccion ni para evaluaciones de calidad.
- La licencia kimi-k31-pro-license condiciona el uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso.
- No hay informacion sobre sesgos, alucinacion o cobertura idiomatica, ya que no procede evaluacion funcional.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto de pruebas, no un modelo mantenido para uso general.

## Enlaces

- Hugging Face: https://huggingface.co/RadixArk/Kimi-K3.1-4layer-64experts
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia: archivo LICENSE dentro del repositorio de Hugging Face
