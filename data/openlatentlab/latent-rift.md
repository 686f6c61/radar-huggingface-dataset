# OpenLatentLab/LATENT-Rift

## Resumen

LATΞNT Rift (perfil local) es un paquete publicado por OpenLatentLab en Hugging Face que no contiene pesos de un modelo propio, sino un conjunto de herramientas y plantillas para ejecutar inferencia local sobre un GGUF externo de 4,92 GB en cuantización Q4_K_M, identificado en la model card como Grok OSS Apollyon Heretic 8B (familia Llama 3.1 8B). El objetivo declarado es analizar afirmaciones de lanzamientos de tokens en Solana, contrastándolas con la tabla de asignación y los permisos de mint, e incluye utilidades específicas para piscinas DLMM de Meteora.

El repositorio incluye una plantilla de chat, una hoja de trabajo (`desk.py`, basada solo en la biblioteca estándar de Python), un constructor local de GGUF, ejemplos (`example.json`, `dlmm-example.json`) y un archivo de configuración de "Stack" (`LATENT-Rift.json`) que se importa en la aplicación de OpenLatent. La inferencia propiamente dicha no se realiza con artefactos alojados en este repositorio: el usuario debe aportar su propia copia autorizada del GGUF.

Es relevante ahora por su enfoque de verificación estructurada y ejecución en dispositivo (on-device) para auditoría de afirmaciones cripto, pero el repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB, lo que indica que no distribuye pesos y que su madurez y adopción son mínimas. La licencia declarada es Apache 2.0, aunque el modelo subyacente se rige por sus propios términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el perfil; el GGUF externo referenciado corresponde a la familia Llama 3.1 8B |
| Parametros totales | No disponible (el modelo base externo se identifica como 8B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF de 4,92 GB referenciado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (perfil); el modelo base se rige por sus propios terminos |
| Formato de pesos | No incluidos en el repo; GGUF externo (llama.cpp). El repo aporta JSON, plantillas y scripts Python |

## Arquitectura y entrenamiento

La model card no describe ninguna arquitectura ni proceso de entrenamiento propio: LATΞNT Rift es un perfil de configuración y un conjunto de utilidades que delega la generación de texto en un GGUF externo de la familia Llama 3.1 8B, ejecutado mediante llama.cpp. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni técnicas de alineación como RLHF o DPO, ni para el perfil ni para el modelo base referenciado.

La innovación del paquete es de tipo flujo de trabajo: una hoja de trabajo determinista (`desk.py`) que suma porcentajes de asignación, detecta déficits o excesos, registra campos ausentes y señala controles a revisar (autoridades de mint y freeze), combinada con una plantilla de prompt que selecciona preguntas de seguimiento a partir de los campos introducidos. Para Meteora DLMM incluye una utilidad (`desk.py --pool`) que calcula rangos de bins y su comportamiento ante subidas y bajadas de precio de 12 bins. El Stack usa un modo "Think" con Second Opinion, Plain English y Launch contradiction, implementado mediante plantilla de prompt, no mediante un modo de razonamiento entrenado.

## Capacidades

- Análisis de afirmaciones de lanzamientos de tokens: contraste de claims con tablas de asignación, autoridades de mint y freeze, y referencias de vesting.
- Detección de inconsistencias aritméticas en asignaciones (porcentajes que no suman 100, déficits y excesos).
- Registro explícito de campos ausentes o marcados como `unknown` como huecos de evidencia.
- Selección de preguntas de seguimiento basada en los campos introducidos en la hoja de trabajo.
- Cálculo de rangos de bins y cobertura para piscinas DLMM de Meteora (rango estrecho de 21 bins y rango amplio de 61 bins en el ejemplo SOL/USDC).
- Ejecución local con llama.cpp y plantilla de chat; el modelo base se ejecuta en el dispositivo del usuario.
- Generación de prompts para pegar en un chat local (`--prompt`), sin necesidad de modelo.
- No se declaran capacidades de visión, audio, tool calling, agentes autónomos ni razonamiento multi-paso más allá de la plantilla de preguntas.

## Casos de uso

- Auditoría previa a una inversión en un lanzamiento de Solana: introducir el claim ("supply permanentemente fija") y la tabla de asignación en `example.json`; la hoja de trabajo suma porcentajes, marca el 95% asignado del ejemplo y señala la autoridad de mint activa como contradicción a verificar.
- Revisión de vesting y permisos de mint: registrar cada autoridad como `active`, `revoked` o `unknown` y adjuntar referencias de evidencia; el script deja constancia de los huecos y propone preguntas de seguimiento.
- Verificación de afirmaciones de comisiones en piscinas Meteora DLMM: ejecutar `python3 desk.py --pool` con `dlmm-example.json` para comprobar que un bin step de 4 bps no implica que un LP gane 4 bps en cada swap, y revisar qué bins manejaron los swaps y la cuota del LP.
- Análisis de rangos de liquidez ante movimientos de precio: simular el comportamiento de posiciones estrechas (21 bins, de -7124 a -7104) y amplias (61 bins, de -7144 a -7084) tras una subida o bajada de 12 bins, con resultado de salida del rango o permanencia.
- Formación y divulgación técnica: usar `desk.py` sin modelo para generar hojas de trabajo reproducibles y prompts que ilustren metodología de verificación de evidencia en lanzamientos de tokens.
- Integración en un flujo local de análisis con modelo propio: aportar un GGUF Q4_K_M de Llama 3.1 8B y usar la plantilla de chat para que el modelo formule la siguiente pregunta a investigar a partir de los controles disparados.
- Revisión de documentación de proyectos: comprobar si las afirmaciones públicas sobre suministro, circulación y control de liquidez están respaldadas por los datos declarados, sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 4,92 GB para el GGUF Q4_K_M referenciado, más el tamaño del repositorio (0,0 GB) y los archivos de ejemplo.
- VRAM estimada para inferencia: no disponible en la documentación; para un modelo de 8B en Q4_K_M suele requerirse del orden de 5-7 GB de VRAM o memoria unificada, dato no confirmado por el autor.
- GPU recomendadas: no disponibles; no se especifican A100, H100 ni RTX 4090.
- GPU de consumo: no se confirma compatibilidad, aunque el tamaño del GGUF (4,92 GB) es compatible con tarjetas de consumo de 8 GB o más si se dispone de memoria suficiente; no verificado por el autor.
- Opciones de despliegue: llama.cpp (etiqueta `llama-cpp`), ejecución local con Python 3.10 o superior para la hoja de trabajo; el Stack se importa en la aplicación de OpenLatent (Stacks → Import Stack).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LATΞNT Rift (perfil local) | No disponible (base 8B) | No disponible | Verificación de claims de lanzamientos Solana y Meteora DLMM sobre GGUF externo | Apache 2.0 (perfil) | Hugging Face, 0 descargas |
| Grok OSS Apollyon Heretic 8B (GGUF) | 8B | No disponible | Modelo de chat base usado por Rift | Según su model card (no verificada aquí) | Hugging Face (mradermacher) |
| Llama 3.1 8B (familia) | 8B | No disponible en esta ficha | Modelo generalista de chat e instrucciones | Llama 3.1 Community License | Ampliamente disponible |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas opciones.

## Limitaciones y advertencias

- El repositorio no incluye pesos: la inferencia depende de un GGUF externo cuyos términos de uso deben revisarse por separado; la licencia Apache 2.0 del perfil no cubre el modelo base.
- Los ejemplos son ficticios o hipotéticos (lanzamiento de Solana ficticio, posiciones DLMM hipotéticas); no deben tomarse como asesoramiento financiero ni como verificación de activos reales.
- La documentación advierte de que los porcentajes de asignación por sí solos no establecen suministro circulante, propiedad ni seguridad de la liquidez; es necesario verificar autoridades de mint y freeze del mint real, incluidas restricciones de programa.
- Riesgo de alucinación del modelo base: las preguntas de seguimiento las genera un modelo de 8B; las conclusiones deben contrastarse con evidencia on-chain y documentación oficial.
- Idioma: solo inglés; no se declara soporte de castellano.
- Contexto: no se especifica la longitud de contexto; conversaciones largas o tablas extensas pueden exceder la ventana del modelo base.
- Madurez: 0 descargas, 0 likes, creado y actualizado el mismo día (2027-01-02); el pipeline no está disponible y la etiqueta `inference: false` en la model card indica que el repositorio no está pensado para inferencia directa en el Hub.
- El paquete no puede mover fondos ni proyectar rendimientos, según la propia documentación; cualquier uso en producción debería tratarse como herramienta de apoyo a la revisión, no como oráculo.
- Sesgos del modelo base no evaluados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/OpenLatentLab/LATENT-Rift
- Archivos del repositorio: https://huggingface.co/OpenLatentLab/LATENT-Rift/tree/main
- Licencia: https://huggingface.co/OpenLatentLab/LATENT-Rift/blob/main/LICENSE
- Stack descargable: https://huggingface.co/OpenLatentLab/LATENT-Rift/resolve/main/LATENT-Rift.json?download=true
- Web de OpenLatent: https://openlatent.net/
- Aplicación: https://openlatent.net/app/#models
- Documentación: https://openlatent.net/docs
- Organización en Hugging Face: https://huggingface.co/OpenLatentLab
- X: https://x.com/openlatent
- GitHub: https://github.com/OpenLatentLab/latent
- Modelo base referenciado: https://huggingface.co/mradermacher/grok-oss-Apollyon-8B-heretic-GGUF
- Documentación de autoridades de mint y freeze de Solana: https://spl.solana.com/token/#freezing-accounts
- Piscina SOL/USDC de Meteora: https://www.meteora.ag/dlmm/5rCf1DM8LjKTw4YqhnoLcngyZYeNnQqztScTogYHAS6
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
