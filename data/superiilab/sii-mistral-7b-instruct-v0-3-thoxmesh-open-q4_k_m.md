# superiilab/Sii-Mistral-7B-Instruct-v0.3-ThoxMesh-Open-Q4_K_M

## Resumen

Sii-Mistral-7B-Instruct-v0.3-ThoxMesh-Open-Q4_K_M es una "Sii Capsule" publicada por superiilab: un fichero de 142 MB aproximadamente (.siic) que permite reconstruir de forma verificada el GGUF Q4_K_M de 4,37 GB de Thox-ai/ThoxMesh-Open-7B, derivado a su vez de Mistral-7B-Instruct-v0.3 de Mistral AI. No es un modelo nuevo, sino un mecanismo de distribucion diferencial: en lugar de descargar 4,37 GB de pesos, se descarga la capsula y, junto con el GGUF base Q4_K_M de DuoNeural/Mistral-7B-Instruct-v0.3-GGUF, se restaura el fichero original.

El objetivo es reducir el coste de distribucion de multiples variantes de cuantizacion de un mismo modelo familiar: segun la model card, con el base correcto ya presente se descarga un 96,75 % menos para esta variante, y las seis capsulas de Mistral 7B ocupan 5,20 GB incluyendo el base frente a 26,24 GB de descargas independientes. La restauracion esta pensada para macOS sobre Apple Silicon mediante la herramienta Sii Unfold v0.5.1, con verificacion de firma Ed25519 y de hash SHA-256 del fichero restaurado.

La relevancia es de infraestructura mas que de modelado: propone un formato de empaquetado con integridad criptografica y reconstruccion local para GGUF, aplicable a cualquier variante Q4_K_M de Mistral 7B Instruct v0.3. La arquitectura y el entrenamiento son los de Mistral 7B Instruct v0.3 (transformer denso de aproximadamente 7,2 mil millones de parametros, contexto de 32 768 tokens), con la cuantizacion Q4_K_M aplicada por encima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral 7B Instruct v0.3; sin datos especificos en la ficha del autor) |
| Parametros totales | Aproximadamente 7,2 mil millones (heredados de Mistral 7B Instruct v0.3; no indicado en la ficha) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens (heredada de Mistral 7B Instruct v0.3; no indicada en la ficha) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el base DuoNeural se usa en Q4_K_M y la coleccion cubre seis variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Capsula .siic de 142.039.368 bytes mas base GGUF Q4_K_M de 4.372.815.872 bytes; salida restaurada GGUF `thoxmesh-open-7b-q4_k_m.gguf` de 4.372.815.552 bytes |

Datos adicionales del repositorio: ID `superiilab/Sii-Mistral-7B-Instruct-v0.3-ThoxMesh-Open-Q4_K_M`, tamano del repo 0,1 GB, 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-27.

## Arquitectura y entrenamiento

La capsula no define arquitectura propia: reconstruye el GGUF Q4_K_M de Thox-ai/ThoxMesh-Open-7B (revision `008d08a1e3e78cdc086e2c57662bf90d5447a315`), que a su vez deriva de Mistral-7B-Instruct-v0.3 de Mistral AI (revision `c170c708c41dac9275d1...`). Mistral 7B Instruct v0.3 es un transformer denso de aproximadamente 7,2 mil millones de parametros con atencion por ventanas deslizantes, atencion a grupos de consultas (GQA) y contexto de 32 768 tokens, ajustado para instrucciones con un tokenizador TeKnol v3 y una plantilla de chat con tokens de instruccion. La ficha del autor no documenta el proceso de ajuste de ThoxMesh-Open ni detalles de entrenamiento propios (tokens, composicion del dataset, RLHF o DPO).

La innovacion tecnica de esta publicacion es el formato Sii Capsule: un fichero `.siic` de 142.039.368 bytes (SHA-256 `b6d2d1b7d41e41b1e3022a38dff5de4047d96eee9b5742ad539867b779b8c4b3`) que se combina con el base DuoNeural Q4_K_M (SHA-256 `1234d1ae4fca93ba3c2179c48164b9132f5c309e804696ea427cf1d82ee0ed2a`) para producir un GGUF de 4.372.815.552 bytes (SHA-256 `931f347f14727e6d3dbaa23574bb5f55db3960fa313b884a489992388b45267b`). La restauracion se realiza con Sii Unfold v0.5.1 (cliente con SHA-256 `6be955b30c6e10c175275eff7c7aef1e76d7ceb0735a334ec41dce66357a803f`), que comprueba la firma, localiza o descarga el base y verifica el hash del resultado. El autor reporta 44,98 segundos por restauracion en un M1 Pro con el base ya disponible, excluyendo el tiempo de descarga.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en la linea de Mistral 7B Instruct v0.3; la ficha no detalla capacidades verificadas de forma independiente.
- Razonamiento y generacion de codigo: capacidades esperables del modelo base Mistral 7B Instruct v0.3, no documentadas en esta ficha.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no declara idiomas soportados.
- Capacidades especiales: el paquete aporta verificacion criptografica (firma Ed25519 y SHA-256), distribucion diferencial respecto a un base comun y restauracion nativa en Apple Silicon; no se declaran modos de razonamiento ni etiquetas think.
- Ejecucion local en aplicaciones compatibles con GGUF (llama.cpp y clientes GGUF, segun indica el autor).

## Casos de uso

- Distribucion de cuantizaciones a gran escala: en lugar de alojar seis GGUF independientes de Mistral 7B (26,24 GB), se publica un base comun mas seis capsulas (5,20 GB en total), lo que reduce el ancho de banda por variante en un 96,75 % cuando el usuario ya tiene el base. Util para mirrors, catalogos internos y entornos sin CDN.
- Verificacion de integridad en entornos regulados: el flujo exige comparar SHA-256 del base, de la capsula y del GGUF restaurado, y valida una firma Ed25519. Encaja en pipelines de aprovisionamiento de modelos donde se requiere trazabilidad del artefacto.
- Reproducibilidad en investigacion: fijar las revisiones concretas de base y capsula (hashes de commit en DuoNeural y Thox-ai) permite reconstruir exactamente el mismo Q4_K_M en distintas maquinas y comprobar que el bitstream coincide.
- Desarrollo e inferencia local en Mac Apple Silicon: con el base y la capsula descargados, un desarrollador puede restaurar el GGUF en menos de un minuto en un M1 Pro y abrirlo en una aplicacion GGUF o en llama.cpp, sin descargar 4,37 GB adicionales.
- Ahorro de almacenamiento en etapas de pruebas: mantener varias variantes Q4_K_M de un mismo modelo en un solo equipo es viable compartiendo un unico base, lo que reduce el espacio ocupado frente a copias independientes.
- Auditoria de procedencia de artefactos: el recibo firmado (.siit), la clave publica Ed25519 y el dataset Sii-Verified-Receipts permiten a un equipo de seguridad comprobar que el fichero restaurado proviene del publicador declarado.
- Integracion en scripts de provisionamiento (CI/CD): el restaurador `sii-open` se invoca por linea de comandos y puede encadenarse tras la descarga con `hf download`, con comprobacion posterior mediante `shasum -a 256 -c`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento es de la propia restauracion: 44,98 segundos en un M1 Pro con el base disponible, sin contar la descarga, segun el autor.

## Requisitos de hardware

- Espacio en disco: base GGUF Q4_K_M de 4,372 GB, capsula de 142 MB y GGUF restaurado de 4,373 GB; el autor indica que debe reservarse espacio para el base, los ficheros restaurados completos y ficheros temporales.
- Memoria para inferencia: la aplicacion debe tener memoria suficiente para ejecutar el modelo completo de 7B en Q4_K_M; no se da una cifra de VRAM especifica en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el flujo documentado es para macOS sobre Apple Silicon (restauracion con Sii Unfold v0.5.1) y la ejecucion posterior en aplicaciones GGUF, con instrucciones locales para llama.cpp.
- Opciones de despliegue: llama.cpp y aplicaciones compatibles con GGUF sobre el fichero restaurado `thoxmesh-open-7b-q4_k_m.gguf`; vLLM, Ollama y TGI no se mencionan en la ficha.
- Latencia y throughput: no disponibles, salvo el tiempo de restauracion indicado (44,98 s en M1 Pro, excluida la descarga).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sii-Mistral-7B-Instruct-v0.3-ThoxMesh-Open-Q4_K_M (esta ficha) | ~7,2B (heredados de Mistral 7B Instruct v0.3) | 32 768 tokens (heredados) | Sin benchmarks publicados; 44,98 s de restauracion en M1 Pro | Apache-2.0 | Hugging Face; 0 descargas y 0 likes en la consulta |
| Thox-ai/ThoxMesh-Open-7B (upstream, GGUF Q4_K_M) | ~7,2B | no disponible en la ficha | No disponible | no especificada en la informacion proporcionada | Descarga directa del GGUF de 4,37 GB |
| DuoNeural/Mistral-7B-Instruct-v0.3-GGUF (base Q4_K_M) | ~7,2B | no disponible en la ficha | No disponible | no especificada en la informacion proporcionada | Base comun de las seis capsulas de Mistral 7B |
| Mistral-7B-Instruct-v0.3 (original de Mistral AI) | ~7,2B | 32 768 tokens | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, repo de Mistral AI |

## Limitaciones y advertencias

- No es un modelo independiente: sin el base Q4_K_M exacto de DuoNeural no se puede restaurar; la capsula no contiene los pesos completos por si sola.
- El flujo documentado depende de la herramienta propietaria Sii Unfold v0.5.1 para macOS sobre Apple Silicon y de una cuenta en Super ii; la restauracion en Linux o Windows no esta documentada.
- Los mirrors de Super ii pueden requerir iniciar sesion y el uso de BitTorrent expone la direccion IP y consume ancho de banda de subida.
- La licencia Apache-2.0 figure en los metadatos, pero el autor no documenta la licencia ni las condiciones del modelo intermedio Thox-ai/ThoxMesh-Open-7B; conviene verificar las condiciones de ese eslabon antes de uso comercial.
- Idiomas soportados, sesgos, riesgo de alucinacion y limitaciones de dominio no se detallan en la ficha; al ser un derivado de Mistral 7B Instruct v0.3, estas limitaciones dependen del modelo original y del recorte de cuantizacion Q4_K_M.
- No se han publicado metricas de evaluacion; la calidad se presume igual a la del GGUF upstream solo si la restauracion verifica el SHA-256 (`931f347f14727e6d3dbaa23574bb5f55db3960fa313b884a489992388b45267b`).
- El repositorio tiene 0 descargas y 0 likes y se creo el 2026-12-27: es una publicacion reciente sin validacion externa.
- Las cifras de ahorro y de tiempo de restauracion son del autor y no son comprobables con la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superiilab/Sii-Mistral-7B-Instruct-v0.3-ThoxMesh-Open-Q4_K_M
- Descarga directa de la capsula: https://huggingface.co/superiilab/Sii-Mistral-7B-Instruct-v0.3-ThoxMesh-Open-Q4_K_M/resolve/main/Mistral-7B-Instruct-v0.3-ThoxMesh-Open-Q4_K_M.siic?download=true
- Pagina de la release: https://superii.site/models/releases/sii/Mistral-7B-Instruct-v0.3-ThoxMesh-Open-Q4_K_M
- Explorador de capsulas: https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#Mistral-7B-Instruct-v0.3-DuoNeural-Q4_K_M
- Coleccion de las seis capsulas Mistral 7B: https://huggingface.co/collections/superiilab/sii-capsules-mistral-7b-6b30eaa63195a1105be664eb
- Modelo upstream ThoxMesh-Open-7B: https://huggingface.co/Thox-ai/ThoxMesh-Open-7B/tree/008d08a1e3e78cdc086e2c57662bf90d5447a315
- GGUF Q4_K_M upstream: https://huggingface.co/Thox-ai/ThoxMesh-Open-7B/resolve/008d08a1e3e78cdc086e2c57662bf90d5447a315/thoxmesh-open-7b-q4_k_m.gguf
- Base DuoNeural Mistral-7B-Instruct-v0.3 GGUF: https://huggingface.co/DuoNeural/Mistral-7B-Instruct-v0.3-GGUF/tree/faffb3a6b9f31636d7e974217824ee7375621aa1
- GGUF Q4_K_M del base: https://huggingface.co/DuoNeural/Mistral-7B-Instruct-v0.3-GGUF/resolve/faffb3a6b9f31636d7e974217824ee7375621aa1/Mistral-7B-Instruct-v0.3-Q4_K_M.gguf
- Modelo original Mistral AI: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3/tree/c170c708c41dac9275d1
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Recibo firmado: https://superii.site/torrents/Mistral-7B-Instruct-v0.3/Mistral-7B-Instruct-v0.3-ThoxMesh-Open-Q4_K_M.siit
- Clave publica Ed25519: https://superii.site/keys/superii_ed25519.pk
- Dataset de recibos verificados: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Catalogo y mirrors: https://superii.site/torrent#Mistral-7B-Instruct-v0.3-ThoxMesh-Open-Q4_K_M
- Descarga directa en Super ii: https://superii.site/receive?item=Mistral-7B-Instruct-v0.3-ThoxMesh-Open-Q4_K_M
- Magnet: https://superii.site/receive?item=Mistral-7B-Instruct-v0.3-ThoxMesh-Open-Q4_K_M&mode=magnet
- Torrent: https://superii.site/receive?item=Mistral-7B-Instruct-v0.3-ThoxMesh-Open-Q4_K_M&mode=torrent
