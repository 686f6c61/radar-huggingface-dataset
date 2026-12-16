# rafy2342/vllm-gitops-k3s

## Resumen

`rafy2342/vllm-gitops-k3s` no es un modelo de lenguaje entrenado, sino un repositorio empaquetado como model card en Hugging Face que contiene una pila de despliegue GitOps para servir modelos con vLLM sobre un clúster k3s. El autor, `rafy2342`, lo publica bajo licencia Apache-2.0 y lo vincula al modelo base `Qwen/Qwen2.5-7B-Instruct`, que es el que se sirve a través de la infraestructura descrita. El repositorio incluye Terraform para aprovisionar el namespace y un PVC de caché de modelos, Kustomize para la carga de trabajo (Deployment y Service con una GPU y contexto de 8k), una Application de ArgoCD con auto-reparación apuntando al overlay de producción y un cliente de load testing en Python (`loadtest.py`) que mide TTFT y throughput en streaming.

Su relevancia es operativa: propone un flujo de despliegue donde los cambios en el overlay de Kustomize se revisan vía pull request y ArgoCD sincroniza producción desde git, lo que convierte el control de versiones en el mecanismo de despliegue. Está pensado para homelab y staging, con cambios revisados por git, y deja explícitamente fuera del alcance el ajuste de políticas de autoescalado y el enrutado multi-modelo. No se publican métricas de benchmarks propias: el autor indica que la medición es la salida JSON de `loadtest.py` ejecutado contra el endpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no define un modelo; sirve `Qwen/Qwen2.5-7B-Instruct` mediante vLLM) |
| Parametros totales | no disponible en este repositorio (el modelo base Qwen2.5-7B-Instruct tiene 7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8k (configurado en el Deployment de Kustomize) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (los pesos se descargan del modelo base en tiempo de despliegue; el repositorio contiene manifiestos YAML, Terraform y un script Python) |

## Arquitectura y entrenamiento

El repositorio no entrena ni define una arquitectura de red neuronal propia: es una pila de infraestructura. La arquitectura de despliegue se compone de cuatro capas: Terraform gestiona el namespace y el PVC de caché de modelos (el aprovisionamiento del clúster queda fuera de alcance); Kustomize define la base con un Deployment y un Service para una sola GPU con contexto de 8k, más un overlay de producción con 2 réplicas; ArgoCD declara una Application auto-reparable apuntando al overlay de producción; y `loadtest.py` actúa como cliente de medición de TTFT y throughput en streaming usando solo la biblioteca estándar.

El modelo servido es `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7B parámetros ajustado con instrucciones. El repositorio no documenta detalles de entrenamiento, composición del dataset ni técnicas de alineación del modelo base. Tampoco se describe ninguna innovación técnica de inferencia más allá del uso de vLLM como motor de serving.

## Capacidades

- Generación de texto mediante vLLM expuesto como servicio HTTP en el clúster.
- Despliegue declarativo con Terraform para namespace y almacenamiento de caché de modelos.
- Gestión de la carga de trabajo con Kustomize, con base de una réplica y overlay de producción de dos réplicas.
- Sincronización continua y auto-reparación de producción mediante ArgoCD desde git.
- Flujo de despliegue basado en pull requests: modificar el overlay y fusionar es el mecanismo de despliegue.
- Medición de latencia y rendimiento con `loadtest.py`, que reporta TTFT y throughput en streaming en formato JSON.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento propias del repositorio.

## Casos de uso

- Serving de LLM en homelab: desplegar `Qwen2.5-7B-Instruct` con vLLM sobre un k3s pequeño, usando Terraform para el namespace y el PVC de caché y Kustomize para el Deployment con una GPU y 8k de contexto.
- Staging con cambios revisados por git: cada modificación del overlay de producción pasa por pull request y ArgoCD sincroniza el clúster, de modo que el historial de git actúa como registro de auditoría de despliegues.
- Producción de baja escala con alta disponibilidad básica: el overlay `prod` declara 2 réplicas, lo que permite tolerar el fallo de una instancia durante actualizaciones o reinicios.
- Evaluación de latencia antes de promover: ejecutar `loadtest.py --base-url http://localhost:8000 --n 10` contra el endpoint para obtener TTFT y throughput en JSON y usar esos números como criterio de promoción.
- Reproducibilidad de entornos: al estar la configuración versionada en git y sincronizada por ArgoCD, un clúster nuevo puede reconstruirse aplicando Terraform y el overlay de Kustomize.
- Integración con puertas de evaluación externas: el autor remite al repo `eval-gate` para el gating de promoción, por lo que esta pila encaja como capa de serving de un pipeline que decide qué versión llega a producción.
- Auto-reparación ante deriva de configuración: la Application de ArgoCD con auto-reparación revierte cambios manuales en el clúster que no estén reflejados en git.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no reclama cifras de benchmark sin una ejecución detrás y que la medición es la salida JSON de `loadtest.py` ejecutado contra el endpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio; depende del modelo servido (`Qwen2.5-7B-Instruct`) y de la cuantización elegida, que no se especifica.
- GPU recomendadas: no disponible; el Deployment de Kustomize está configurado para una sola GPU por réplica.
- Cabe en GPU de consumo: no disponible; el autor indica que el dimensionamiento del hardware GPU es responsabilidad del usuario.
- Opciones de despliegue: vLLM como motor de serving, orquestado en k3s con Kustomize, ArgoCD para la sincronización GitOps y Terraform para namespace y PVC de caché.
- Latencia y throughput estimados: no disponible; se obtienen ejecutando `loadtest.py` contra el endpoint desplegado.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con benchmarks comparables, sino una pila de despliegue; no se han encontrado en la información proporcionada alternativas equivalentes de GitOps para vLLM sobre k3s con las que contrastarlo.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código de modelo: es infraestructura. Cualquier evaluación de calidad debe hacerse sobre `Qwen/Qwen2.5-7B-Instruct`.
- El aprovisionamiento del clúster k3s queda fuera del alcance; Terraform solo cubre namespace y PVC de caché.
- El ajuste de políticas de autoescalado y el enrutado multi-modelo están explícitamente fuera de alcance.
- El dimensionamiento de GPU es responsabilidad del usuario; no se proporcionan recomendaciones de hardware.
- No se documentan tipos de cuantización, idiomas soportados ni formato de pesos en el repositorio.
- El contexto configurado en el Deployment es de 8k, inferior al contexto nativo del modelo base; los casos que requieran ventanas mayores necesitarían modificar el manifiesto.
- Orientado a homelab y staging según el propio autor; no hay evidencia de uso en producción a gran escala.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de licencia y las atribuciones correspondientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de su funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/rafy2342/vllm-gitops-k3s
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
