# V3sr/Ling-3.3-flash-dspark-chonk-GGUF

## Resumen

Ling-3.3-flash-dspark-chonk-GGUF es un paquete de cuantizaciones GGUF del modelo boceto (drafter) especulativo DSpark, derivado de inclusionAI/Ling-3.3-flash-dspark y empaquetado por el usuario V3sr para su uso con el runtime chonk.cpp. No es un modelo generativo autonomo, sino un modelo auxiliar de decodificacion especulativa que se empareja con los pesos principales de Ling-3.3-flash-chonk-GGUF para acelerar la inferencia.

El modelo cuenta con 6.428.600.961 parametros en los metadatos del Hub y se distribuye en tres niveles de precision (Q4_K_M, Q8_0 y BF16), con tamanos que van de 3,54 GiB a 11,98 GiB. Se publica bajo licencia MIT y su relevancia actual reside en que permite aplicar decodificacion especulativa sobre modelos Ling-3.3-flash en entornos donde chonk.cpp ofrece soporte para el tipo de draft DSpark, reduciendo la latencia de generacion sin cambiar el modelo base.

El repositorio tiene 47,2 GB en total y 1609 descargas en el momento de la consulta. La ficha se centra en el modelo drafter y en su rol dentro del ecosistema de inferencia acelerada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo boceto (drafter) para decodificacion especulativa DSpark; detalles de arquitectura interna no disponibles |
| Parametros totales | 6.428.600.961 (metadatos del Hub; sumados los pesos del paquete de cuantizacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (3,54 GiB), Q8_0 (6,37 GiB), BF16 (11,98 GiB); en todas se mantienen normas, routers, gates y conf_proj en F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un drafter DSpark reempaquetado a partir del checkpoint corregido `75169994ab63` del modelo base inclusionAI/Ling-3.3-flash-dspark. La model card indica que se preservan los parametros `dflash.expert_group_count=8` y `dflash.expert_group_used_count=4`, lo que sugiere una estructura con grupos de expertos en el componente de draft; no se dispone de detalles adicionales sobre la arquitectura interna del transformer o del mecanismo de especulacion.

La cuantizacion mantiene en F32 las normas, routers, gates y la proyeccion de confianza (conf_proj), mientras que el resto de matrices se cuantiza a Q4_K_M, Q8_0 o BF16 segun la variante. El reempaquetado se verifico con Gate-5, segun la model card. No se describe el proceso de entrenamiento, el volumen de tokens ni la composicion del dataset del modelo base.

## Capacidades

- Decodificacion especulativa como drafter emparejado con el modelo principal Ling-3.3-flash-chonk-GGUF mediante chonk.cpp.
- Generacion de texto en el pipeline de text-generation junto con el modelo base (el drafter por si solo no genera respuestas completas).
- Integracion con `llama-server` de chonk.cpp usando `--spec-type draft-dspark` y `-md` para apuntar al archivo GGUF del drafter.
- Control del numero maximo de tokens especulados por paso con `--spec-draft-n-max` (el ejemplo de la model card usa 7).
- Soporte de offloading completo a GPU con `-ngl 99`.
- Capacidades conversacionales heredadas del modelo base, aunque el drafter no las expone de forma directa.

## Casos de uso

- Aceleracion de inferencia en produccion: el drafter se carga con `llama-server` junto al modelo principal para reducir la latencia de generacion mediante decodificacion especulativa con hasta 7 tokens candidatos por paso.
- Despliegue en entornos con VRAM limitada: la variante Q4_K_M (3,54 GiB) permite anadir la aceleracion especulativa a un servidor donde el modelo principal ya ocupa la mayoria de la memoria.
- Servidores de baja latencia para APIs internas: emparejar el drafter con Ling-3.3-flash-chonk-GGUF permite servir peticiones de texto con menor tiempo por token en configuraciones con GPU unica.
- Referencia de maxima fidelidad: la variante BF16 (11,98 GiB) sirve para validar la calidad de la salida especulada frente a las cuantizaciones Q4_K_M y Q8_0 antes de elegir una variante de produccion.
- Experimentacion con decodificacion especulativa: investigadores que trabajan en chonk.cpp pueden evaluar el impacto de `--spec-draft-n-max` y del tipo de cuantizacion del drafter en el throughput.
- Reproducibilidad de entornos: los checksums SHA-256 publicados permiten verificar la integridad de los GGUF en pipelines de despliegue automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del drafter en inferencia: aproximadamente 3,54 GiB en Q4_K_M, 6,37 GiB en Q8_0 y 11,98 GiB en BF16, solo para los pesos del drafter; hay que sumar la memoria del modelo principal Ling-3.3-flash-chonk-GGUF.
- Opciones de despliegue: chonk.cpp mediante `llama-server` con `--spec-type draft-dspark` y `-ngl 99`; compatible con el formato GGUF y con el modelo principal del mismo runtime.
- Cabida en GPU de consumo: la variante Q4_K_M es la mas adecuada para GPUs de consumo si el modelo principal se cuantiza agresivamente (el ejemplo de la model card usa IQ2_XS para el principal).
- Datos de latencia y throughput: no disponibles en la informacion proporcionada.
- El parametro `-cmoe` del ejemplo indica soporte de offloading de expertos en chonk.cpp, lo que permite mover parte de la memoria del modelo principal a otro dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V3sr/Ling-3.3-flash-dspark-chonk-GGUF | 6.428.600.961 | no disponible | Drafter especulativo GGUF | MIT | Hugging Face |
| inclusionAI/Ling-3.3-flash-dspark | no disponible | no disponible | Modelo base del drafter | no disponible en la informacion | Hugging Face |
| V3sr/Ling-3.3-flash-chonk-GGUF | no disponible | no disponible | Modelo principal GGUF | no disponible en la informacion | Hugging Face |

No se dispone de informacion sobre otros drafters especulativos comparables para el mismo modelo base.

## Limitaciones y advertencias

- Es un modelo boceto: no debe usarse de forma autonoma para generar texto, ya que requiere el modelo principal Ling-3.3-flash-chonk-GGUF.
- La model card advierte que una subida inicial del 25 de diciembre estaba corrupta; hay que usar el checkpoint corregido `75169994ab63` y comprobar los checksums SHA-256 publicados.
- La decodificacion especulativa solo produce aceleracion si el drafter va bien calibrado con el modelo principal; el impacto real en throughput no esta documentado.
- El runtime chonk.cpp es un proyecto del mismo autor del repositorio; el soporte de `--spec-type draft-dspark` depende de esa implementacion concreta.
- No hay datos sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del drafter, ya que estos se heredan del modelo base y no se documentan aqui.
- La licencia MIT del paquete no garantiza que el modelo base subyacente tenga las mismas condiciones; conviene revisar la licencia de inclusionAI/Ling-3.3-flash-dspark antes de un uso comercial.

## Enlaces

- Repositorio del paquete: https://huggingface.co/V3sr/Ling-3.3-flash-dspark-chonk-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Modelo principal emparejado: https://huggingface.co/V3sr/Ling-3.3-flash-chonk-GGUF
- Runtime chonk.cpp: https://github.com/V3sr/chonk.cpp
- Releases de chonk.cpp: https://github.com/V3sr/chonk.cpp/releases
- Discusion del proyecto: https://github.com/V3sr/chonk.cpp/discussions/18
- Contacto: andy@v3sr.ca
