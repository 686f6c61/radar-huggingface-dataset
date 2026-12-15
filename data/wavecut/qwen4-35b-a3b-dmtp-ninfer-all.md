# WaveCut/Qwen4-35B-A3B-DMTP-NInfer.all

## Resumen
Qwen4-35B-A3B-DMTP-NInfer.all es un modelo borrador (draft model) de 684,5 MiB en BF16 desarrollado por WaveCut para el motor de inferencia NInfer-all, un fork de NInfer. No es un modelo generativo autonomo: se carga junto al modelo objetivo Qwen4-35B-A3B para acelerar la decodificacion especulativa, proponiendo hasta siete tokens por ronda que el modelo objetivo verifica en paralelo. Su funcion es reducir la latencia de generacion en continuaciones predecibles sin modificar el fichero del modelo objetivo ni la tabla de n-gramas existente.

El modelo se apoya en la arquitectura DMTP (Draft Multi-Token Prediction) y en el bloque MTP nativo del modelo objetivo. El primer token lo propone el bloque MTP del target; a partir de ese token, el estado oculto que lo predijo, el ultimo token emitido y caracteristicas del target, el borrador predice hasta seis tokens adicionales en paralelo. El modelo objetivo verifica la cadena y solo los tokens aceptados entran en el historial comprometido.

Es relevante ahora porque la decodificacion especulativa se ha convertido en una tecnica estandar para reducir latencia en modelos MoE grandes, y este artefacto demuestra un enfoque ligero (menos de 1 GiB) que no requiere reentrenar ni reemplazar el modelo objetivo. No obstante, su soporte depende de una build de desarrollo de NInfer-all: la release publica del 13 de diciembre de 2026 (2026-12-13.5) no incluye DMTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DMTP (Draft Multi-Token Prediction) sobre bloque MTP nativo de Qwen4-35B-A3B |
| Parametros totales | no disponible (pesos de 684,5 MiB en BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 posiciones, sujeto a memoria disponible |
| Tipos de cuantizacion | BF16 (unico formato publicado) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | .ninfer (formato propietario de NInfer, version v3) |

## Arquitectura y entrenamiento
El modelo es un borrador de decodificacion especulativa disenado para el motor NInfer-all. El modelo objetivo Qwen4-35B-A3B tiene cuatro flujos, 40 capas, un vocabulario de 248.320 tokens, MTP nativo, embeddings en dispositivo y cabeza de salida completa. El borrador consume el primer token propuesto por el bloque MTP del target, el estado oculto que lo predijo, el ultimo token emitido y caracteristicas del target, y predice hasta seis tokens adicionales en paralelo. La longitud de borrador configurable va de `--draft-tokens 2` a `7` (incluyendo el primer token), con valor por defecto 7.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. La model card no documenta el proceso de entrenamiento del borrador. La innovacion tecnica destacable es el mecanismo DMTP en si: un borrador ligero que aprovecha el estado oculto del target para proponer cadenas de tokens en paralelo, con verificacion por parte del modelo objetivo y sin necesidad de modificar el fichero del target ni la tabla de n-gramas.

## Capacidades
- No genera texto de forma autonoma; funciona exclusivamente como borrador de decodificacion especulativa junto a Qwen4-35B-A3B.
- Propone cadenas de hasta siete tokens por ronda (incluyendo el primer token del MTP nativo).
- Verificacion de cadenas por parte del modelo objetivo: solo los tokens aceptados y la salida propia del target entran en el historial.
- Soporte de concurrencia de hasta 8 slots: dos solicitudes activas pueden obtener hasta 3 borradores cada una; tres o cuatro solo reciben el token MTP; con cinco o mas el motor decodifica de forma normal.
- Compatible con la tabla de n-gramas BF16 de NInfer-all y con el fichero objetivo existente sin modificaciones.
- Entrada de texto en una sola GPU, sin Vision, sin adaptadores de bucle y sin copy drafting.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multilingues propias: esas capacidades residen en el modelo objetivo.

## Casos de uso
- Aceleracion de generacion de JSON estructurado: en continuaciones predecibles como salidas JSON, el borrador propone cadenas de hasta 7 tokens que el target verifica, reduciendo el numero de pasos de decodificacion y la latencia percibida.
- Traduccion larga: en traducciones extensas con alta previsibilidad local, DMTP amortiza el coste extra de computo del borrador si el target acepta suficientes tokens por ronda.
- Servidores de inferencia con un solo slot: configuracion recomendada (`--max-concurrency 1`, `--max-context 8192`, `--prefill-chunk 512`, `--kv-dtype int8`) para despliegues en una unica GPU con latencia reducida.
- Comparacion de modos de decodificacion: permite evaluar DMTP frente a MTP nativo (`--spec mtp --draft-tokens 2`) y frente a decodificacion sin borrador (`--spec none`) sobre los mismos prompts.
- Integracion en pipelines existentes de NInfer-all: al no requerir cambios en el fichero del target ni en la tabla de n-gramas, se puede anadir como overlay en despliegues ya operativos.
- Experimentacion con decodificacion especulativa en modelos MoE: util para investigar el equilibrio entre longitud de borrador, tasa de aceptacion y throughput en Qwen4-35B-A3B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones en Linux con GeForce RTX 4090 de 24 GB a 450 W, CUDA 12.9.2 y perfil de dispositivo calibrado, pero el texto proporcionado se corta antes de incluir las cifras.

## Requisitos de hardware
- VRAM adicional para el borrador: 684,5 MiB de pesos y 80 MiB de KV de borrador por secuencia a 32.768 posiciones, mas snapshots y workspace.
- GPU recomendada en la model card: GeForce RTX 4090 de 24 GB a 450 W (Linux, CUDA 12.9.2).
- Cabe en GPU de consumo: si, el borrador ocupa menos de 1 GiB; el modelo objetivo Qwen4-35B-A3B requiere hardware adicional no especificado en la informacion disponible.
- Despliegue: exclusivamente mediante NInfer-all (fork de NInfer), desde sus releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer upstream no lo soporta.
- Contexto maximo: hasta 262.144 posiciones, sujeto a memoria disponible.
- Latencia y throughput: no disponibles (las mediciones se mencionan pero no se incluyen en la informacion proporcionada).

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (borradores de decodificacion especulativa para Qwen4-35B-A3B). Como referencia interna del mismo autor, existe el modo MTP nativo (`--spec mtp --draft-tokens 2`) y la decodificacion sin borrador (`--spec none`), pero no se aportan cifras comparativas.

## Limitaciones y advertencias
- No puede generar texto por si solo: es un overlay que requiere Qwen4-35B-A3B como modelo objetivo.
- Compatibilidad restringida: solo funciona en NInfer-all, no en NInfer upstream. La release publica del 13 de diciembre de 2026 (2026-12-13.5) no incluye soporte DMTP; hay que verificar con `ninfer-serve --help` que `dmtp` aparece bajo `--spec`.
- El soporte DMTP se probo en una build de desarrollo, no en una release estable.
- Concurrencia limitada: con tres o cuatro solicitudes activas solo se obtiene el token MTP; con cinco o mas el motor decodifica de forma normal sin borrador.
- Sin soporte de Vision, adaptadores de bucle ni copy drafting; entrada solo de texto en una GPU.
- El beneficio depende del prompt: un borrador mas largo solo compensa si el target acepta suficientes tokens; la model card recomienda comparar ambos modos en los prompts propios.
- Licencia Apache 2.0: permite uso comercial, pero el software de inferencia (NInfer-all) tiene su propia licencia no especificada en la informacion disponible.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas del borrador; estas cuestiones dependen del modelo objetivo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-DMTP-NInfer.all
- Modelo base: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Modelo objetivo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Target UD-IQ4_XS con bloque MTP: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer.all
- Tabla de n-gramas BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer.all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Contacto del autor (patrocinio): https://selit.ski/#contact
- Paper referenciado en tags: arxiv:2611.37561 (no verificado en la informacion proporcionada)
