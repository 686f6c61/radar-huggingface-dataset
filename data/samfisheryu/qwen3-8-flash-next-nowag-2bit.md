# Samfisheryu/Qwen3.8-flash-next-nowag-2bit

## Resumen

Qwen3.8-flash-next-nowag-2bit es un checkpoint de inferencia en texto cuantizado a aproximadamente 2 bits por peso de experto mediante la técnica NoWAG, derivado de RadixArk/Qwen3.8-Flash-Next-NVFP4, a su vez basado en Qwen/Qwen3.8-Flash-Next. Lo publica el usuario Samfisheryu y está empaquetado para el motor de servicio BigRabbit (Proyecto ProjectDMX), no para `AutoModel` de Transformers. El paquete incluye los expertos enrutados NoWAG entrenados, los pesos no experto sin modificar, todos los tensores MTP y las tablas PLE, con un tamaño de descarga de aproximadamente 91,6 GiB.

El modelo emplea arquitectura MoE con 48 capas de mezcla de expertos y 512 expertos por capa (D=6, asignaciones empaquetadas en 12 bits, un codebook BF16 compartido y normalizadores BF16 entrenados). Su relevancia actual reside en que reduce el coste de memoria de los expertos a unos 2 bits por peso (unos 29 GiB para la porción NoWAG), aunque las tablas PLE ocupan por sí solas unos 47,7 GiB y condicionan el requisito real de RAM o VRAM. El proyecto BigRabbit aún no está abierto al público según la model card, por lo que la disponibilidad práctica del motor está pendiente.

El modelo solo admite inglés y chino (`en`, `zh`), con licencia Qwen Community License 1.0, y su uso está condicionado por las restricciones de esa licencia comunitaria. No hay datos de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (48 capas MoE, 512 expertos por capa, D=6); MTP y tablas PLE incluidas |
| Parametros totales | no disponible (el recuento no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NoWAG a ~2 bits por peso de experto (asignaciones empaquetadas en 12 bits, codebook BF16 compartido, normalizadores BF16); pesos no experto heredados del base en NVFP4/BF16 según corresponda |
| Idiomas soportados | inglés (`en`), chino (`zh`) |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`, licencia `other`) |
| Formato de pesos | safetensors (raíz e índice) más directorio `nowag/` con pesos de expertos NoWAG; no directamente cargable por Transformers `AutoModel` |

## Arquitectura y entrenamiento

El checkpoint parte de RadixArk/Qwen3.8-Flash-Next-NVFP4 (revisión 7b719225242aacd3dbd3f9407468c2ee9a9d2594) y sustituye únicamente los expertos enrutados FP4 del modelo principal por expertos NoWAG entrenados. La arquitectura es de mezcla de expertos: 48 capas MoE con 512 expertos por capa, factor de reducción D=6, asignaciones empaquetadas en 12 bits, un codebook BF16 compartido y normalizadores BF16 entrenados, lo que da aproximadamente 2 bits por peso de experto excluyendo normalizadores. Los pesos no experto, las tablas PLE y todos los tensores MTP del modelo base se conservan sin cambios. El empaquetado no reentrena ni recuantiza los expertos: los tensores de experto son idénticos a los de la revisión original solo-expertos del repositorio.

El modelo base incluye MTP (multi-token prediction), que el motor BigRabbit aprovecha para decodificación especulativa nativa activada por defecto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en este checkpoint derivado. La model card indica explícitamente que esta actualización de empaquetado no reclama nuevos resultados de benchmarks ni garantías de precisión.

## Capacidades

- Generación de texto en inglés y chino.
- Conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Inferencia con decodificación especulativa mediante MTP nativo en el motor BigRabbit.
- Mezcla de expertos con 512 expertos por capa y 48 capas MoE, con enrutamiento cuantizado NoWAG.
- Pesos de expertos a ~2 bits por peso que reducen la huella de los expertos a unos 29 GiB.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles en la información proporcionada.
- Etiquetas think: no se mencionan en la model card; no confirmadas.

## Casos de uso

- Servicio de chat multilingüe en inglés y chino: despliegue con BigRabbit mediante `br serve` para atender conversaciones multi-turno con el template de chat incluido en el repo.
- Inferencia con presupuesto de memoria ajustado por expertos: el formato NoWAG de ~2 bits reduce la porción de expertos a unos 29 GiB, adecuado para entornos donde los pesos FP4 de expertos no caben.
- Despliegue con tablas PLE en disco: usando `--host-table-backend disk` se pueden mantener las tablas PLE (unos 47,7 GiB) fuera de RAM/VRAM y liberar recursos para los expertos.
- Evaluación comparativa de cuantización: el paquete permite medir el impacto de NoWAG frente al base NVFP4 en el mismo entorno BigRabbit, sin necesidad de descargar ni configurar el modelo base por separado.
- Inferencia paralela en dos GPU: con `--tp-size 2 --gpu 0,1` se puede repartir la carga entre dos aceleradores para servir el checkpoint.
- Pipeline de generación de texto en producción con decodificación especulativa: MTP nativo activado por defecto para reducir latencia de generación en el motor BigRabbit.
- Alojamiento de modelos derivados de Qwen bajo licencia comunitaria: uso en entornos que ya cumplen la Qwen Community License 1.0 para el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica de forma explícita que esta actualización de empaquetado no reclama nuevos resultados de benchmarks ni garantías de precisión.

## Requisitos de hardware

- Descarga total: aproximadamente 91,6 GiB (tamaño del repo 98,3 GB).
- Expertos NoWAG: unos 29 GiB; no es el único requisito de memoria.
- Tablas PLE: unos 47,7 GiB adicionales; pueden mantenerse en disco con `--host-table-backend disk`.
- RAM de host: la model card advierte de que hay que reservar RAM de host suficiente para los pesos y el runtime.
- Dos GPU: soportado con `--tp-size 2 --gpu 0,1`.
- GPU concretas recomendadas (A100, H100, RTX 4090, etc.): no disponible.
- Encaje en GPU de consumo: no disponible; no se infiere del tamaño de pesos ni del recuento de parámetros.
- Opciones de despliegue: motor BigRabbit (`br serve`); no compatible directamente con Transformers `AutoModel`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se cita decodificación especulativa MTP activada por defecto, sin cifras.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Samfisheryu/Qwen3.8-flash-next-nowag-2bit | objetivo | no disponible | no disponible | Qwen Community 1.0 | pesos públicos; motor BigRabbit pendiente de apertura |
| RadixArk/Qwen3.8-Flash-Next-NVFP4 | modelo base | no disponible | no disponible | no disponible en la información | referencia de origen |
| Qwen/Qwen3.8-Flash-Next | modelo original | no disponible | no disponible | Qwen Community 1.0 | modelo original citado |

No se dispone de datos de parámetros, contexto ni rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El motor BigRabbit es el único soporte declarado; según la model card, el repositorio `ProjectDMX/BigRabbit` aún no está abierto al público, por lo que no se puede ejecutar el modelo hasta su publicación.
- Los pesos no son cargables directamente con Transformers `AutoModel`; requieren el motor BigRabbit o el interfaz de override de expertos.
- Idiomas limitados a inglés y chino; no se declara soporte para castellano.
- Longitud de contexto no disponible; no se puede evaluar su idoneidad para contextos largos.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada.
- Licencia Qwen Community License 1.0: impone restricciones de uso comunitario que deben revisarse antes de un despliegue comercial.
- La cuantización NoWAG a ~2 bits puede degradar la precisión frente al base NVFP4; la model card no ofrece garantías ni métricas.
- El requisito de RAM/VRAM real es mucho mayor que los ~29 GiB de expertos, por las tablas PLE (~47,7 GiB) y el runtime; conviene planificar en consecuencia.
- No se han publicado benchmarks para este checkpoint.
- El recuento de parámetros no está verificado; no debe inferirse del tamaño de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Samfisheryu/Qwen3.8-flash-next-nowag-2bit
- Revisión original solo-expertos: https://huggingface.co/Samfisheryu/Qwen3.8-flash-next-nowag-2bit/tree/b06a52c505efce0b6ec7689057b15304fdeee048
- Modelo base cuantizado: https://huggingface.co/RadixArk/Qwen3.8-Flash-Next-NVFP4
- Revisión del modelo base: https://huggingface.co/RadixArk/Qwen3.8-Flash-Next-NVFP4/tree/7b719225242aacd3dbd3f9407468c2ee9a9d2594
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Guía de instalación de BigRabbit: https://github.com/ProjectDMX/BigRabbit/blob/main/docs/install.md#install-from-source
- Licencia: https://huggingface.co/Samfisheryu/Qwen3.8-flash-next-nowag-2bit/blob/main/LICENSE
