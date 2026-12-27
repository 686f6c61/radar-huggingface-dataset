# superiilab/Sii-Mistral-7B-Instruct-v0.3-Abliterated-Q4_K_M

## Resumen

Sii-Mistral-7B-Instruct-v0.3-Abliterated-Q4_K_M es una "Sii Capsule" publicada por superiilab: un paquete de 198,71 MB que permite reconstruir de forma verificable el GGUF Q4_K_M de Mistral-7B-Instruct-v0.3 en su variante abliterated, es decir, con las direcciones de rechazo eliminadas del espacio de activaciones. No es un modelo nuevo, sino un mecanismo de distribucion diferencial que evita volver a descargar 4,37 GB completos si el usuario ya dispone del base Q4_K_M de DuoNeural/Mistral-7B-Instruct-v0.3-GGUF.

El modelo subyacente es Mistral 7B Instruct v0.3, un transformer denso de 7.240 millones de parametros con 32.768 tokens de contexto y ventana deslizante, originalmente publicado por Mistral AI bajo licencia Apache 2.0. La variante abliterated procede de mradermacher y la cuantizacion de referencia, de huihui-ai y mradermacher respectivamente. La Capsule anade verificacion de firma Ed25519 y comprobacion SHA-256 del GGUF restaurado.

Es relevante para desarrolladores que trabajan en Apple Silicon y quieren reproducir un GGUF Q4_K_M con integridad criptografica sin descargar el binario completo en cada variante, aunque actualmente el repositorio registra 0 descargas y 0 likes y la herramienta de restauracion (Sii Unfold) es exclusiva de macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral 7B) |
| Parametros totales | 7.240 millones (modelo subyacente; no disponible en la ficha del repo) |
| Parametros activos | No aplica (denso) |
| Longitud de contexto | 32.768 tokens (modelo subyacente Mistral 7B Instruct v0.3) |
| Tipos de cuantizacion | Q4_K_M (GGUF), unica variante de esta Capsule |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Capsule propietaria .siic que restaura un GGUF Q4_K_M |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de Mistral AI con Grouped-Query Attention, sliding window attention y embeddings rotatorios, en su version instruct v0.3 (contexto ampliado a 32K y tokenizador v3). Sobre esa base se aplica la tecnica de abliteration: se identifican las direcciones del espacio residual asociadas al rechazo en un conjunto de prompts dañinos y se proyectan fuera de la matriz de pesos, de modo que el modelo pierde la tendencia a declinar peticiones sin reentrenar.

La Capsule propiamente dicha no contiene pesos del modelo, sino un delta de aproximadamente 198,71 MB que, combinado con el GGUF base de DuoNeural/Mistral-7B-Instruct-v0.3-GGUF, restaura byte a byte el GGUF de 4.372.816.576 bytes con SHA-256 `a53f0632d9ffe2a329b0a979626b226b7b0c959219d1ab03d295820cfedd9d15`. La distribucion es diferencial: la misma base de DuoNeural sirve para las seis Capsules Mistral de superiilab, lo que reduce el total de seis descargas independientes (26,24 GB) a 5,20 GB incluyendo la base.

## Capacidades

- Generacion de texto en ingles y otros idiomas europeos (no se detalla la cobertura exacta).
- Razonamiento, codigo y matematicas basicas, heredados de Mistral 7B Instruct v0.3.
- Modo instruct con plantilla de chat Mistral v0.3 (etiquetas `[INST]` y `[/INST]`).
- Respuestas con menor probabilidad de rechazo gracias a la abliteration, incluyendo prompts sensibles o controvertidos.
- Ejecucion local en Apple Silicon mediante llama.cpp u otras aplicaciones compatibles con GGUF.
- Verificacion criptografica del modelo restaurado mediante SHA-256 y firma Ed25519 de Super ii.
- No soporta tool calling, function calling, agentes, vision, audio ni modo thinking; no hay indicacion de ello en la ficha.

## Casos de uso

- **Distribucion de variantes de modelos en equipos Mac**: un equipo con la base DuoNeural Q4_K_M descargada puede obtener esta variante abliterated con un solo archivo de 198,71 MB en lugar de 4,37 GB, lo que reduce ancho de banda en almacenes internos o redes lentas.
- **Reproducibilidad y auditabilidad de binarios**: el repositorio publica SHA-256 de base, Capsule y GGUF restaurado, junto con firmas Ed25519 y recibos en datasets/superiilab/Sii-Verified-Receipts; util para fijar exactamente el binario usado en una linea base de evaluacion.
- **Evaluacion de seguridad de modelos abliterated**: investigadores que comparan comportamiento de rechazo antes y despues de la abliteration pueden reproducir la variante Q4_K_M sin depender de enlaces de terceros.
- **Asistentes conversacionales locales sin censura**: el modelo hereda las capacidades instruct de Mistral 7B y se puede usar en interfaces de chat local (Ollama, LM Studio, llama.cpp), aunque no hay datos publicados de calidad tras la abliteration.
- **Pruebas de pipelines de cuantizacion GGUF**: sirve como referencia para validar que un proceso de reconstruccion diferencial produce un binario byte a byte identico al upstream de mradermacher en el commit `6dc4ce9ecfbf429d5894ad78e878022061a83750`.
- **Prototipado con memoria limitada en portatiles Apple Silicon**: al ser un GGUF Q4_K_M de 7B, cabe en Mac con 8-16 GB unificados; util para pruebas de prompt engineering en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento publicado es operativo: el release de Super ii registro **48,39 segundos** para una restauracion completa en un M1 Pro con la base ya descargada, excluyendo el tiempo de descarga.

## Requisitos de hardware

- **VRAM/RAM estimada**: el GGUF Q4_K_M pesa 4,37 GB; en la practica requiere entre 5 y 6 GB de memoria unificada o VRAM para inferencia con contexto moderado (estimacion habitual para 7B Q4_K_M, no confirmada por el autor).
- **GPU recomendadas**: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100); en CPU es viable con AVX2.
- **Consumer GPU**: si, cabe en cualquier GPU con 8 GB o mas de VRAM; tambien en Apple Silicon M1/M2/M3 con 16 GB unificados.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio y cualquier aplicacion compatible con GGUF. La restauracion de la Capsule requiere Sii Unfold v0.5.1 (macOS sobre Apple Silicon, client SHA-256 `6be955b30c6e10c175275eff7c7aef1e76d7ceb0735a334ec41dce66357a803f`).
- **Latencia y throughput**: no disponibles. El unico dato medido es 48,39 segundos de restauracion en M1 Pro.
- **Espacio en disco**: reservar espacio para la base (4,37 GB), el archivo restaurado (4,37 GB) y temporales. En el caso de seis Capsules con la misma base, 5,20 GB totales frente a 26,24 GB en descargas independientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sii-Mistral-7B-Instruct-v0.3-Abliterated-Q4_K_M | 7,24B (base) | 32.768 | Capsule .siic que restaura GGUF Q4_K_M | Apache 2.0 | Hugging Face (0 descargas) |
| mradermacher/Mistral-7B-Instruct-v0.3-abliterated-GGUF | 7,24B | 32.768 | GGUF Q4_K_M standalone (4,37 GB) | Apache 2.0 | Hugging Face |
| DuoNeural/Mistral-7B-Instruct-v0.3-GGUF | 7,24B | 32.768 | GGUF Q4_K_M (base requerida, 4,37 GB) | Apache 2.0 | Hugging Face |
| Mistral 7B Instruct v0.3 (original) | 7,24B | 32.768 | safetensors, GGUF | Apache 2.0 | Mistral AI / Hugging Face |

La Capsule no compite en rendimiento con las anteriores: reduce el tamano de descarga en un 95,46% cuando la base ya esta presente, pero anade una dependencia de software (Sii Unfold) y esta restringida a macOS/Apple Silicon.

## Limitaciones y advertencias

- **No es un modelo independiente**: sin el GGUF base de DuoNeural no se puede reconstruir el modelo; la Capsule sola no es utilizable.
- **Restauracion solo en macOS Apple Silicon**: Sii Unfold v0.5.1 es exclusivo de macOS; no hay instrucciones para Linux o Windows.
- **Dependencia de instalador remoto**: el script `install-unfold.sh` se descarga via curl y se firma con una clave Ed25519 publicada en el sitio del proyecto; requiere confianza en superii.site.
- **Abliteration sin evaluacion publicada**: no hay datos de calidad ni de seguridad tras la abliteration; se espera un aumento de respuestas a peticiones dañinas y posible degradation en tareas instruct.
- **Riesgo de alucinacion**: inherente a Mistral 7B; la abliteration no lo mitiga y puede agravarlo al reducir el rechazo.
- **Idiomas no especificados**: la ficha no declara cobertura multilingue; el modelo subyacente rinde mejor en ingles.
- **Licencia Apache 2.0**: permite uso comercial, pero el GGUF upstream y la variante abliterated proceden de terceros cuyas condiciones incompletas habria que verificar.
- **Cero adopcion**: 0 descargas y 0 likes en el momento de redactar la ficha; sin comunidad que valide el integro funcional.
- **Latencia de inferencia no publicada**: no hay datos de throughput para produccion.
- **Caveat de integridad**: la Capsule solo garantiza bytes SHA-256; no garantiza el comportamiento del modelo ni su idoneidad para casos de uso concretos.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/superiilab/Sii-Mistral-7B-Instruct-v0.3-Abliterated-Q4_K_M
- Base: https://huggingface.co/DuoNeural/Mistral-7B-Instruct-v0.3-GGUF/tree/faffb3a6b9f31636d7e974217824ee7375621aa1
- GGUF abliterated upstream: https://huggingface.co/mradermacher/Mistral-7B-Instruct-v0.3-abliterated-GGUF/tree/6dc4ce9ecfbf429d5894ad78e878022061a83750
- Pagina del release: https://superii.site/models/releases/sii/Mistral-7B-Instruct-v0.3-Abliterated-Q4_K_M
- Coleccion de seis Capsules Mistral: https://huggingface.co/collections/superiilab/sii-capsules-mistral-7b-6b30eaa63195a1105be664eb
- Instalador Sii Unfold: https://superii.site/install-unfold.sh
- Verificador de base: https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#Mistral-7B-Instruct-v0.3-DuoNeural-Q4_K_M
- Recibo firmado: https://superii.site/torrents/Mistral-7B-Instruct-v0.3/Mistral-7B-Instruct-v0.3-Abliterated-Q4_K_M.siit
- Clave publica Ed25519: https://superii.site/keys/superii_ed25519.pk
- Recibos verificados: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Catalogo BitTorrent: https://superii.site/torrent#Mistral-7B-Instruct-v0.3-Abliterated-Q4_K_M
