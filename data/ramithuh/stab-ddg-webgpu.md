# ramithuh/stab-ddg-webgpu

## Resumen

`ramithuh/stab-ddg-webgpu` es un paquete de pesos en formato safetensors preparado para ejecutarse en navegador mediante WebGPU, que empaqueta los modelos StaB-ddG desarrollados originalmente por el grupo de Deng et al. (2025) en el repositorio upstream `LDeng0205/StaB-ddG`. StaB-ddG es un modelo de prediccion de cambios en la energia libre de union (ΔΔG) para diseno de proteinas, con dos variantes: una para afinidad de union proteina-proteina (PPI) y otra para estabilidad de plegamiento de monomeros.

La relevancia de esta ficha radica en que no se trata de un modelo de lenguaje, sino de un modelo especializado en biologia computacional que ha sido reempaquetado en shards de safetensors de menos de 25 MB para su ejecucion nativa en navegador con WebGPU. El autor reporta verificacion numerica contra la implementacion original en PyTorch con 118/118 tests pasando y errores relativos de RMS de 3.35e-6 en GPU, lo que indica una portabilidad numerica muy cuidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de prediccion de ΔΔG basado en StaB-ddG; probablemente red neuronal sobre representaciones de ProteinMPNN, no confirmado en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre estructuras de proteina) |
| Tipos de cuantizacion | int8, fp16, fp32 |
| Idiomas soportados | no disponible (no aplica; modelo de biologia estructural) |
| Licencia | MIT |
| Formato de pesos | safetensors, en shards de <= 25 MB para WebGPU |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de StaB-ddG. Lo que si se indica es que el modelo upstream se invoca junto con ProteinMPNN en la verificacion, lo que sugiere que StaB-ddG consume representaciones o embeddings derivados de ProteinMPNN como entrada para predecir ΔΔG. El paquete incluye dos variantes: `stabddg.pt` para ΔΔG de union proteina-proteina y `stability_finetuned.pt` para ΔΔG de plegamiento de monomeros.

No se dispone de informacion sobre el numero de tokens o estructuras de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de refinamiento como RLHF o DPO (no aplicables en este dominio). La innovacion tecnica destacable de este repositorio concreto es el reempaquetado en shards de safetensors de tamano reducido (<= 25 MB) y en tres precisiones (int8, fp16, fp32) para ejecucion en navegador con WebGPU, con verificacion numerica frente a la implementacion original en PyTorch.

## Capacidades

- Prediccion de ΔΔG de union proteina-proteina (afinidad de union) mediante la variante `stabddg`.
- Prediccion de ΔΔG de estabilidad de plegamiento de monomeros mediante la variante `stability_finetuned`.
- Ejecucion nativa en navegador con WebGPU (Chromium/Vulkan verificado en NVIDIA GB10).
- Multiples precisiones: int8 (~1.8 MB por variante), fp16 (~3.3 MB) y fp32 (~6.4 MB).
- Verificacion numerica frente a PyTorch: 118/118 tests, peor relRMS no-ddG de 3.35e-6, ddG <= 5 ULPs; cross-check en estructura 815-aa 5-chain `3hae.pdb` con 2.04e-7 en wt_dG y 2 ULPs en binding_ddG.
- No es un modelo de generacion de texto; no soporta tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Diseno de proteinas en navegador: investigadores pueden cargar el modelo en una aplicacion web con WebGPU para evaluar mutaciones y su impacto en ΔΔG sin necesidad de infraestructura GPU en servidor.
- Filtrado de variantes en pipelines de diseno de proteinas: usar `stabddg` para priorizar candidatos con mayor afinidad de union PPI antes de sintesis experimental.
- Evaluacion de estabilidad de monomeros: usar `stability_finetuned` para descartar disenos con ΔΔG de plegamiento desfavorable en fases tempranas de diseno.
- Herramientas educativas o demos interactivas: al caber en shards de ~1.8 MB en int8, el modelo puede distribuirse en aplicaciones web ligeras para demostrar conceptos de biologia estructural.
- Integracion en cuadernos o entornos de analisis: los safetensors permiten cargar los pesos en Python para analisis offline de mutaciones sobre estructuras PDB.
- Validacion cruzada de resultados: al estar verificado numericamente frente a PyTorch, puede usarse como referencia para comprobar implementaciones propias de prediccion de ΔΔG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada es de equivalencia numerica frente a la implementacion original en PyTorch (118/118 tests, relRMS <= 3.35e-6, ddG <= 5 ULPs), no de rendimiento predictivo frente a datasets de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos ocupan ~1.8 MB (int8), ~3.3 MB (fp16) o ~6.4 MB (fp32) por variante, por lo que caben en cualquier GPU consumer e incluso en memoria integrada.
- GPU recomendadas: cualquier GPU con soporte WebGPU (NVIDIA GB10 verificado en Chromium/Vulkan); tambien GPUs integradas modernas con WebGPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con WebGPU.
- Opciones de despliegue: navegador con WebGPU (Chromium/Vulkan), y carga de safetensors en Python/PyTorch para ejecucion offline.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion recibida.

## Limitaciones y advertencias

- Modelo especializado en biologia estructural; no es un modelo de lenguaje y no debe evaluarse con benchmarks de NLP.
- No se dispone de informacion sobre sesgos, dominios de aplicacion cubiertos ni generalizacion fuera de las estructuras de entrenamiento.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de predicciones inexactas fuera de la distribucion de entrenamiento (no cuantificado en la informacion disponible).
- La licencia MIT permite uso comercial, pero se recomienda citar Deng et al. (2025) segun la atribucion indicada por el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en 2026-12-16; se trata de un paquete reciente y poco validado por la comunidad.
- La verificacion numerica reportada es del autor; no se ha auditado de forma independiente en la informacion disponible.
- El tamano del repo se reporta como 0.0 GB, lo que sugiere que los shards pueden no estar completamente subidos o que el calculo de tamano no se ha actualizado; conviene verificar la integridad de los archivos antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ramithuh/stab-ddg-webgpu
- Repositorio upstream StaB-ddG: https://github.com/LDeng0205/StaB-ddG
- Referencia de cita: Deng et al. (2025)
